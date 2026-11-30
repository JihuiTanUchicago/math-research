import sys,json,time,os,itertools,collections,random,subprocess
MYARGV=list(sys.argv)
exec(open('r274.py').read().split("\nif __name__=='__main__'")[0])
shard=int(MYARGV[1]); budget=float(MYARGV[2]); t0=time.time()
S=side4()
if not os.path.exists('r274_reps.json'):
    eidx={frozenset(e):k for k,e in enumerate(C5)}; perms=[]
    for sg in (1,-1):
        for t in range(5):
            pv=[(sg*i+t)%5 for i in range(5)]; p=[0]*10
            for k,(a,b) in enumerate(C5): p[k]=eidx[frozenset((pv[a],pv[b]))]
            for i in range(5): p[5+i]=5+pv[i]
            perms.append(p)
    act=lambda m,p: sum(1<<p[w] for w in range(10) if m>>w&1)
    seen={}; reps=[]
    for i,x in enumerate(S):
        Sp=span(x['k']); key=min(tuple(sorted(act(z,p) for z in Sp)) for p in perms)
        if key not in seen: seen[key]=i; reps.append(i)
    json.dump(reps,open('r274_reps.json','w'))
reps=json.load(open('r274_reps.json'))
cl=lambda i: S[i]['cls']
pairs=[(i,j) for ai,i in enumerate(reps) for j in reps[ai:] if cl(i)[1]+cl(j)[1]<=cl(i)[0]+cl(j)[0] and not (cl(i)[0]==0 and cl(j)[0]==0)]
fn='r274_progress_%d.json'%shard
st=json.load(open(fn)) if os.path.exists(fn) else {'next':0,'pairs':0,'rank8':0,'pass':0,'flag':0,'passing':[]}
mine=pairs[shard::2]
while st['next']<len(mine) and time.time()-t0<budget:
    chunk=mine[st['next']:st['next']+100]
    out=so8([soline(pair(S[i],S[j])) for i,j in chunk])
    assert len(out)==len(chunk)
    for (i,j),o in zip(chunk,out):
        st['pairs']+=1
        if o[2]<0: st['flag']+=1; st['passing'].append(['flag',i,j]); continue
        st['rank8']+=o[3]; st['pass']+=o[4]
        if o[4]: st['passing'].append([i,j,o[5]])
    st['next']+=len(chunk); json.dump(st,open(fn,'w'))
print('shard',shard,'| reps',len(reps),'| rep pairs in residue (unordered)',len(pairs),'| mine',len(mine),'done',st['next'],'| rank-8 classes tested',st['rank8'],'| passing',st['pass'],'| flagged (too big)',st['flag'],st['passing'][:5],'| t=%.0f'%(time.time()-t0))
