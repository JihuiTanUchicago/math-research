import sys,json,time,os,collections,subprocess
exec(open('r251.py').read().split("k3=collections.Counter()")[0])
exec("def conv"+open('r246.py').read().split("def conv")[1].split("def solve_aff")[0])
t0=time.time()
side1=json.load(open('r271_side.json'))
with open('r279_side1.txt','w') as f:
    ents=[(ri,x,C) for ri,rows in enumerate(side1) for x,C in rows]; f.write('%d\n'%len(ents))
    for ri,x,C in ents: f.write(' '.join('%d '%len(c)+' '.join(map(str,c)) for c in C)+'\n')
json.dump([[ri,x] for ri,x,C in ents],open('r279_keys1.json','w'))
S=json.load(open('r273_side4.json')); reps=json.load(open('r274_reps.json'))
sh=lambda m: (m&1)|((m>>1)<<7)
if not os.path.exists('r279_side2.txt'):
    keys=[]; lines=[]
    for i in reps:
        K=S[i]['k']; Sp=set(span(list(K))); seen=set()
        for y in range(1,1024):
            if y in Sp: continue
            cos=min(y^s for s in Sp)
            if cos in seen: continue
            seen.add(cos); T=conv(T0,n,list(K)+[y])
            C=[[sh(t>>4) for t in T if t&15==1<<j] for j in range(4)]
            lines.append(' '.join('%d '%len(c)+' '.join(map(str,c)) for c in C)); keys.append([i,y])
    open('r279_side2.txt','w').write('%d\n'%len(lines)+'\n'.join(lines)+'\n'); json.dump(keys,open('r279_keys2.json','w'))
print('side tables ready: side 1',len(ents),'| side 2',len(json.load(open('r279_keys2.json'))),'| t=%.0f'%(time.time()-t0))
