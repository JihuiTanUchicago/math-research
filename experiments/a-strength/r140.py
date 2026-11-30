import itertools,sys,time,collections,subprocess
src=open('r113b.py').read().split("\nif __name__=='__main__':")[0].replace("f.write('8 '+","f.write('%d '%NVc+")
exec(src)
def tensor(nv,edges):
    ne=len(edges); return ne+nv,{(1<<k)|(1<<(ne+v))|(1<<(ne+w)) for k,(v,w) in enumerate(edges)}
def strength(nv,edges):
    global NVc
    NVc,C=tensor(nv,edges)
    k1=killers(C,1)
    if k1: return 1,'1 (slice)'
    k2=killers(C,2)
    for B in k2:
        Tc,L=coordinatise(C,B)
        for M in ([1,2],[2,1],[1,3],[3,1],[2,3],[3,2]):
            sts=bsat([([L[0],L[1],-2,-2,-2,-2],recoordk(Tc,L,M))],'r140')
            if 's SATISFIABLE' in sts: return 2,'1 (SAT on a 2-dim killer)'
    if k2: return 2,'2 (slices; strength 1 UNSAT on all %d two-dim killers)'%len(k2)
    lam,r,ks=decide(C,'r140',maxk4=4000); return lam,r
tri=[(0,1),(1,2),(0,2)]
G=[('K2',2,[(0,1)],1,1),('P3',3,[(0,1),(1,2)],1,1),('K3',3,tri,2,1),('K3+K2',5,tri+[(3,4)],3,2),('paw',4,tri+[(2,3)],2,2),('C4',4,[(0,1),(1,2),(2,3),(3,0)],2,2),('P4',4,[(0,1),(1,2),(2,3)],2,2),('2K2',4,[(0,1),(2,3)],2,2)]
t0=time.time()
for name,nv,ed,vc,nu in G:
    try: lam,r=strength(nv,ed)
    except Exception as e: lam,r='?','ERROR %r'%e
    print('%-6s n=%d vc=%d matching=%d lambda=%s  s: %s  %.0fs'%(name,len(ed)+nv,vc,nu,lam,r[:90],time.time()-t0),flush=True)
