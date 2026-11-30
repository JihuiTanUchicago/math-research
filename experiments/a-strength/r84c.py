import itertools, json
exec(open('r84b.py').read().split("allowed=[]")[0])
allowed=[]
for i in range(6):
    A=[m for m in quad if inspan([a+b-c for a,b,c in zip(vec(m),vec(1<<F[i]),vec(Tm[0]))])]
    allowed.append(A); print(names[F[i]],len(A),':',' , '.join(show({m}) for m in A))
tot=sum(len(A) for A in allowed); print('bits',tot)
sols=0; best=(99,None); nL=0
ranges=[range(1<<len(A)) for A in allowed]
for combo in itertools.product(*ranges):
    Q=[set(A[k] for k in range(len(A)) if (c>>k)&1) for A,c in zip(allowed,combo)]
    if lhs(Q)!=T: continue
    nL+=1
    d=defect(Q)
    if len(d)<best[0]: best=(len(d),Q)
    if not d: sols+=1
print('assignments satisfying (L):',nL,' with zero defect:',sols,' min defect size',best[0])
for i in range(6): print(names[F[i]],':',show(best[1][i]))
print('defect',show(defect(best[1])))
