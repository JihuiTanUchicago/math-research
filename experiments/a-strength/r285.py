import sys,json,time,os,collections,subprocess
MYARGV=list(sys.argv)
exec(open('r251.py').read().split("k3=collections.Counter()")[0])
exec("def conv"+open('r246.py').read().split("def conv")[1].split("def solve_aff")[0])
v=lambda *a: sum(1<<i for i in a)
R3=[[v(0),v(7),v(9)],[v(0,5),v(7),v(9)],[v(0,5,6),v(7),v(9)],[v(5),v(6),v(8)],[v(5),v(6,7),v(8)]]
S=json.load(open('r273_side4.json')); t0=time.time()
fmt=lambda C: ' '.join('%d '%len(c)+' '.join(map(str,c)) for c in C)
A=[]
for K in R3:
    T=conv(T0,n,list(K)); A.append(fmt([[t>>3 for t in T if t&7==1<<j] for j in range(3)]))
lines=[]; keys=[]
for ri in range(5):
    for q,x in enumerate(S):
        lines.append(A[ri]+' '+fmt([[m<<7 for m in c] for c in x['C']])); keys.append((ri,q))
o=[l for l in subprocess.run(['sat/fo7'],input='\n'.join(lines)+'\n',capture_output=True,text=True).stdout.split('\n') if l.strip()]
assert len(o)==len(lines)
tab=collections.Counter(); disc=[]; surv=[]
for (ri,q),l in zip(keys,o):
    adm=int(l.split()[1]); cls=tuple(S[q]['cls']); cover=(ri==3)
    pred=(cover and cls in ((0,0),(1,1),(2,0),(2,2))) or cls==(2,0)
    tab[('cover' if cover else 'non-cover',cls,'adm>0' if adm>0 else 'adm=0')]+=1
    if pred!=(adm>0): disc.append((ri,q,cls,adm))
    if adm>0: surv.append((ri,q,adm))
for k,vv in sorted(tab.items(),key=str): print('  ',k,vv)
print('pairs',len(lines),'| discrepancies with the hand classification of round 259:',len(disc),disc[:5],'| pairs with admissible > 0:',len(surv),'| total admissible',sum(s[2] for s in surv),'| t=%.0f'%(time.time()-t0))
json.dump([[ri,q,adm] for ri,q,adm in surv if ri==3 and tuple(S[q]['cls'])==(0,0)],open('r285_cover_indep.json','w'))
