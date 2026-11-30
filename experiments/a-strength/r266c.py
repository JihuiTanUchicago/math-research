import sys
exec(open('r266.py').read().split("\nif __name__=='__main__'")[0])
y=lambda i:1<<i
Q=[{y(7)|y(8),y(2)|y(7)},{y(7)|y(10)},{y(11)|y(12)},{y(11)|y(13),y(0)|y(11)},{y(14)|y(15)},{y(14)|y(16)},{y(17)|y(18)}]; R={y(17)|y(19)}
Tc=set()
for j in range(7): Tc^=pm({1<<j},Q[j])
P=Pair.__new__(Pair); P.C=[{t&~127 for t in Tc if t&127==1<<k} for k in range(7)]; P.T2=[t for t in Tc if bin(t&127).count('1')==2]; P.m4={}; P.ucache={}
P.CC={(k,l):P.e4(pm(P.C[k],P.C[l])) for k in range(7) for l in range(k+1,7)}
B=[0]*7
for a,b in ((0,1),(2,3),(4,5)): B[a]|=1<<b; B[b]|=1<<a
print('control, true arrangement:',P.test(1<<6,B))
B2=[0]*7
for a,b in ((0,2),(1,3),(4,5)): B2[a]|=1<<b; B2[b]|=1<<a
print('control, wrong arrangement:',P.test(1<<6,B2))
import time,json
st=json.load(open('r265_rep0.json')); Pp=Pair(reps[0],K2); t0=time.time()
for i in range(200):
    u,cb,M=st['orbits'][i]; Pp.test(u,liftB(cb,M))
print('200 cases: %.3f s per case'%((time.time()-t0)/200))
