import sys,json,time,os,collections
MYARGV=list(sys.argv)
exec(open('r251.py').read().split("k3=collections.Counter()")[0])
exec("def conv"+open('r246.py').read().split("def conv")[1].split("def solve_aff")[0])
t0=time.time()
if not os.path.exists('r278_reps5.json'):
    eidx={frozenset(e):k for k,e in enumerate(C5)}; tabs=[]
    for sg in (1,-1):
        for t in range(5):
            pv=[(sg*i+t)%5 for i in range(5)]; p=[0]*10
            for k,(a,b) in enumerate(C5): p[k]=eidx[frozenset((pv[a],pv[b]))]
            for i in range(5): p[5+i]=5+pv[i]
            tabs.append([sum(1<<p[w] for w in range(10) if x>>w&1) for x in range(1024)])
    seen=set(); reps=[]
    for line in open('r251_C5_k5.txt'):
        k=tuple(map(int,line.split()))
        if not k: continue
        Sp=span(list(k)); key=min(tuple(sorted(tb[z] for z in Sp)) for tb in tabs)
        if key not in seen: seen.add(key); reps.append(k)
    json.dump(reps,open('r278_reps5.json','w')); print('dim-5 killers: dihedral reps',len(reps),'t=%.0f'%(time.time()-t0),flush=True)
reps=json.load(open('r278_reps5.json'))
shard=int(MYARGV[1]); out=[]; t1=time.time()
for k in reps[shard::2]:
    T=conv(T0,n,list(k)); Cs=[[t>>5 for t in T if t&31==1<<j] for j in range(5)]
    T2=[[t&31,t>>5] for t in T if bin(t&31).count('1')==2]
    T3=sum(1 for t in T if bin(t&31).count('1')==3)
    out.append({'k':list(k),'C':Cs,'T2':T2,'d':sum(1 for c in Cs if not c),'T3':T3})
json.dump(out,open('r278_side5_%d.json'%shard,'w')); print('shard',shard,'converted',len(out),'| %.4f s each'%((time.time()-t1)/len(out)),'| t=%.0f'%(time.time()-t0))
