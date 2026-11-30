import sys,collections,time,json,os
exec(open('r217.py').read().split("if __name__")[0])
ed=C5+[(5+i,5+(i+1)%5) for i in range(5)]; n,T=tensor(10,ed); cov=[10,12,13,15,17,18]
r1={10:10,12:13,13:12,15:15,17:17,18:18}; r2={10:10,12:12,13:13,15:15,17:18,18:17}; sw={10:15,12:17,13:18,15:10,17:12,18:13,-1:-1}
for d in (r1,r2): d[-1]=-1
def comp(a,b): return {x:b[a[x]] for x in a}
idm={x:x for x in cov+[-1]}; grp=[idm]
changed=True
while changed:
    changed=False
    for g in list(grp):
        for h in (r1,r2,sw):
            c=comp(g,h)
            if c not in grp: grp.append(c); changed=True
def key(a,g): return tuple(sorted(tuple(sorted((g[a[2*i]],g[a[2*i+1]]))) for i in range(5)))
A=[a for a in arrangements(cov,5) if sum(1 for i in range(5) if a[2*i]>=0 and a[2*i+1]>=0)>=2]
reps={}
for a in A:
    k=min(key(a,g) for g in grp)
    reps.setdefault(k,a)
R=list(reps.values())
def typ(a):
    s=c=0
    for i in range(5):
        x,y=a[2*i],a[2*i+1]
        if x>=0 and y>=0:
            if (x<15)==(y<15): s+=1
            else: c+=1
    return (s,c)
if len(sys.argv)==1:
    print('group order',len(grp),'placements',len(A),'representatives',len(R)); 
    for a in R: print(typ(a),a)
else:
    w=int(sys.argv[1]); tl=float(sys.argv[2]); t0=time.time(); out=[]
    order=sorted(range(len(R)),key=lambda i:(-typ(R[i])[1],i))
    for i in order[w::2]:
        if time.time()-t0>520-tl: break
        r=batchN([(n,R[i],T)],'r218_%d'%w,tl,10); out.append((i,typ(R[i]),R[i],r[0] if r else 'none')); print(out[-1],flush=True)
    json.dump(out,open('r218_out%d.json'%w,'w'))
