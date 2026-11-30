import sys,time
exec(open('r271.py').read().split("\nif __name__=='__main__'")[0])
g=list(reps[0])+[x<<10 for x in K2]
line=quadlines(g); print('line:',line[:200]); 
t0=time.time(); o=subprocess.run(['sat/fo7'],input=line+'\n',capture_output=True,text=True,timeout=20).stdout; print('fo7:',o.strip(),'%.2f s'%(time.time()-t0))
G=Gen(g); dims=[G.first(u,cap=0)[1] for u in range(1,128)]; print('ref max',max(dims),'count>=3',sum(1 for d in dims if d>=3),'hist',sorted(collections.Counter(dims).items()))
print('sizes of quadrics',[len(c) for c in G.C])
