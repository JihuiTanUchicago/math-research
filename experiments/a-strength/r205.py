import sys,os,collections,time
w=int(sys.argv[1]) if len(sys.argv)>1 else -1
sys.argv=['r192.py','prism','none']
exec(open('r192.py').read())
nv=7; edges=[(i,(i+1)%7) for i in range(7)]; ne=7; t0=time.time()
R1=[t for t in setup(nv,edges) if len(t[4])==1]
def nm(m): return '+'.join('u%d'%v for v in range(nv) if m>>v&1)
if w<0:
    rot=lambda m: ((m<<1)|(m>>6))&127
    keys=[]
    for S,Q,cols,F,ab in R1:
        print([nm(x) for x in sorted(S) if bin(x).count('1')==1],'F',ab)
        k=set(S); orb=set()
        for i in range(7): orb.add(frozenset(k)); k={rot(x) for x in k}
        keys.append(min(tuple(sorted(o)) for o in orb))
    print('rank-1 K_U:',len(R1),'orbits under rotation:',len(set(keys)))
else:
    S,Q,cols,F,ab=R1[0]; reps=[]; seen=set()
    for z in range(1,1<<ne):
        if z in seen or z in F: continue
        reps.append(z); seen|={z^f for f in F}
    st=collections.Counter(); c=0
    for i,h in enumerate(GL3):
        if i%2!=w: continue
        pend=[]
        for z in reps:
            N,slots,T=instance(Q,ab+[z],h,ne,nv); pend.append((N,[slots[0],0,slots[2],1,slots[4],-1],T))
        st.update(batch(pend,'r205_%d'%os.getpid(),3)); c+=len(pend)
    print('C7 rank 1, dim Y = 2, worker',w,'classes z',len(reps),'instances',c,dict(st),'%.0fs'%(time.time()-t0))
