import sys,os,collections,time
sys.argv=['r192.py','prism','none']
exec(open('r192.py').read())
nv=7; edges=[(i,(i+1)%7) for i in range(7)]; ne=7; t0=time.time(); pend=[]; cnt=collections.Counter()
for S,Q,cols,F,ab in setup(nv,edges):
    r=len(ab)
    if r>2: continue
    for h in GL3:
        N,slots,T=instance(Q,ab,h,ne,nv)
        slots=[slots[0],0,slots[2],(1 if r==2 else -1),slots[4],-1]; cnt['r%d Y=F'%r]+=1; pend.append((N,slots,T))
st=collections.Counter(); i=0
while i<len(pend):
    st.update(batch(pend[i:i+500],'r204c_%d'%os.getpid(),3)); i+=500
print('C7 degenerate Y = F:',dict(cnt),dict(st),'%.0fs'%(time.time()-t0))
