import itertools,subprocess,collections,time
src=open('r159.py').read(); src=src[:src.index("testP('K3+K2'")]
exec(src)
def run(name,nv,edges,budget):
    global NVc
    t0=time.time(); ne=len(edges); n=ne+nv; NVc=n; T={(1<<k)|(1<<(ne+v))|(1<<(ne+w)) for k,(v,w) in enumerate(edges)}; xm=(1<<ne)-1
    res=collections.Counter(); fails=[]
    for B in kl(n,3,T):
        K=span(B); KU=[x for x in K if x and not x&xm]; KX=[x for x in K if x and not x&~xm]
        if len(span(KU+KX))!=8: continue       # not split
        bu=[]; 
        for x in sorted(KU):
            if len(span(bu+[x]))>len(span(bu)): bu.append(x)
        bx=[]
        for x in sorted(KX):
            if len(span(bx+[x]))>len(span(bx)): bx.append(x)
        PB=bu+bx; du=len(bu); um=(1<<du)-1
        pure=lambda i: (i&um)==i or (i&~um)==i
        Tc,L=coordinatise(set(T),PB)
        allI=[(f(L),recoordk(Tc,L,M)) for f,M in S3r]
        pureI=[(f(L),recoordk(Tc,L,M)) for f,M in S3r if pure(M[2]) and sum(pure(z) for z in (M[0],M[1],M[0]^M[1]))>=2]
        da='s SATISFIABLE' in bsat(allI,'r162',tl=5)
        dp=('s SATISFIABLE' in bsat(pureI,'r162',tl=5)) if (da and pureI) else False
        res[(du,3-du,'decomposable' if da else 'barren','pure ok' if dp else ('-' if not da else 'NO pure'))]+=1
        if da and not dp: fails.append(PB)
        if time.time()-t0>budget: res['TIME GUARD HIT']+=1; break
    nmf=lambda m:'+'.join(['x%d%d'%edges[i] for i in range(ne) if m>>i&1]+['u%d'%v for v in range(nv) if m>>(ne+v)&1])
    print(name,'split 3-dim killers by (dim U part, dim X part, status, pure):')
    for k,v in sorted(res.items(),key=str): print('   ',k,v)
    for PB in fails[:5]: print('   no pure decomposition on <'+', '.join(nmf(b) for b in PB)+'>')
tri=[(0,1),(1,2),(0,2)]
run('K3+K2',5,tri+[(3,4)],80); run('K4',4,tri+[(0,3),(1,3),(2,3)],120)
