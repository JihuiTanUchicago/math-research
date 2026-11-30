import sys,json,time,os,itertools,collections,subprocess
exec(open('r246.py').read().split("\nif __name__=='__main__'")[0])
n=10; C5=[(i,(i+1)%5) for i in range(5)]
T0={(1<<e)|(1<<(5+v_))|(1<<(5+w)) for e,(v_,w) in enumerate(C5)}
v=lambda *a: sum(1<<i for i in a)
reps=[[v(0),v(7),v(9)],[v(0,5),v(7),v(9)],[v(0,5,6),v(7),v(9)],[v(5),v(6),v(8)],[v(5),v(6,7),v(8)]]
t0=time.time()
if not os.path.exists('r271_side.json'):
    side=[]
    for K in reps:
        S=set(span(list(K))); seen=set(); rows=[]
        for x in range(1,1024):
            if x in S: continue
            cos=min(x^s for s in S)
            if cos in seen: continue
            seen.add(cos); T=conv(T0,n,list(K)+[x])
            assert all(t&7 for t in T)
            rows.append((x,[[t>>3 for t in T if t&7==1<<j] for j in range(3)]))
        side.append(rows); print('rep',len(side)-1,'classes',len(rows),'t=%.0f'%(time.time()-t0),flush=True)
    json.dump(side,open('r271_side.json','w'))
side=json.load(open('r271_side.json'))
sh=lambda m: (m&1)|((m>>1)<<7)
tot=collections.Counter(); hits=[]
for i in range(5):
    for j in range(i,5):
        lines=[]; keys=[]
        for xa,ca in side[i]:
            for xb,cb in side[j]:
                qs=[list(c) for c in ca]+[[sh(m) for m in c] for c in cb]+[[]]
                lines.append(' '.join('%d '%len(c)+' '.join(map(str,c)) for c in qs)); keys.append((xa,xb))
        o=[l for l in subprocess.run(['sat/fo7'],input='\n'.join(lines)+'\n',capture_output=True,text=True).stdout.split('\n') if l.strip()]
        assert len(o)==len(lines)
        c=collections.Counter(int(l.split()[1]) for l in o)
        for l,k in zip(o,keys):
            if int(l.split()[1]): hits.append((i,j,k[0],k[1],int(l.split()[1])))
        tot.update(c); print('rep pair',(i,j),'killers',len(lines),'| admissible-count histogram',sorted(c.items()),'| t=%.0f'%(time.time()-t0),flush=True)
print('TOTAL killers',sum(tot.values()),'| with admissible arrangements',len(hits)); json.dump(hits,open('r271_hits.json','w'))
