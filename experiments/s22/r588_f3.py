import itertools,time,sys
exec(open('r587_fp.py').read().split('p=int(sys.argv[1])')[0])
p=3; out=[]
cases=[]
for p0,q1,s2,p3,q3,s3,p1,p2,q0,s0 in itertools.product(range(3),repeat=10):
    if not(q3 and s3 and p3): continue
    b=(q1+s2+p0)%3
    if any((q3*s3*L*L+b*L+p3)%3==0 for L in (1,2)): continue
    cases.append(([p0,p1,p2,p3],[q0,q1,0,q3],[s0,0,s2,s3]))
import random; random.Random(1).shuffle(cases); print(len(cases),"no-root instances; testing",int(sys.argv[1]),flush=True)
for P,Qv,S in cases[:int(sys.argv[1])]:
    t=time.time(); res=Qge(tensor(4,3,P,Qv,S),3,3); print(P,Qv,S,res,f"[{time.time()-t:.0f}s]",flush=True)
