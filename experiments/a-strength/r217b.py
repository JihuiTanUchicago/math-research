import sys,collections,time
exec(open('r217.py').read().split("if __name__")[0])
w=int(sys.argv[1]); tl=float(sys.argv[2]); t0=time.time()
ed=C5+[(5+i,5+(i+1)%5) for i in range(5)]; n,T=tensor(10,ed); cov=[10+0,10+2,10+3,10+5,10+7,10+8]
A=list(arrangements(cov,5)); mine=A[w::2]
res=[]
for i in range(0,len(mine),5): res+=batchN([(n,a,T) for a in mine[i:i+5]],'r217_%d'%w,tl,10)
c=collections.Counter(res); print('2C5, 5 pairs, worker',w,'arrangements',len(A),'mine',len(mine),dict(c),'%.0fs'%(time.time()-t0))
for a,r in zip(mine,res):
    if r=='s SATISFIABLE': print('SAT arrangement',a)
    if r=='s UNSATISFIABLE': print('UNSAT arrangement',a)
