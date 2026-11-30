import sys,os,collections,time,itertools
sys.argv=['r192.py','prism','none']
exec(open('r192.py').read())
G['C7']=[(i,(i+1)%7) for i in range(7)]
GL2=[(a,b,c,d) for a in (0,1) for b in (0,1) for c in (0,1) for d in (0,1) if (a*d+b*c)%2]
def sub2(T,v1,v2,g):
    img={v1:{1<<v for v,c in ((v1,g[0]),(v2,g[1])) if c}, v2:{1<<v for v,c in ((v1,g[2]),(v2,g[3])) if c}}; vm=(1<<v1)|(1<<v2); R=set()
    for mono in T:
        P={mono&~vm}
        for v in (v1,v2):
            if mono>>v&1: P=pm(P,img[v])
        R^=P
    return R
for name,nv,pairs in (('W5',6,[(5,i) for i in range(5)]),('C7',7,[(i,j) for i in range(7) for j in range(i+1,7) if (j-i)%7 not in (1,6)])):
    ed=G[name]; ne=len(ed); t0=time.time(); st=collections.Counter(); nk=0
    T0={(1<<e)|(1<<(ne+v))|(1<<(ne+w)) for e,(v,w) in enumerate(ed)}
    for i,j in pairs:
        alive=[e for e,(v,w) in enumerate(ed) if i not in (v,w) and j not in (v,w)]
        if len(alive)!=3: continue
        nk+=1; pend=[]
        for g in GL2:
            Tg=sub2(T0,ne+i,ne+j,g)
            for h in GL3:
                pend.append((ne+nv,[ne+i,alive[0],ne+j,alive[1],-1,alive[2]],resub(sorted(Tg),alive,h)))
        st.update(batch(pend,'r206_%d'%os.getpid(),3))
    print(name,'K_U = two vertex variables with forced rank 3:',nk,'| instances',sum(st.values()),dict(st),'%.0fs'%(time.time()-t0),flush=True)
