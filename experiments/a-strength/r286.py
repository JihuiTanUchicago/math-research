import sys,json,time,os,collections,subprocess,random
exec(open('r251.py').read().split("k3=collections.Counter()")[0])
exec("def conv"+open('r246.py').read().split("def conv")[1].split("def solve_aff")[0])
random.seed(286)
v=lambda *a: sum(1<<i for i in a)
R3=[[v(0),v(7),v(9)],[v(0,5),v(7),v(9)],[v(0,5,6),v(7),v(9)],[v(5),v(6),v(8)],[v(5),v(6,7),v(8)]]
eidx={frozenset(e):k for k,e in enumerate(C5)}; tabs=[]
for sg in (1,-1):
    for t in range(5):
        pv=[(sg*i+t)%5 for i in range(5)]; p=[0]*10
        for k,(a,b) in enumerate(C5): p[k]=eidx[frozenset((pv[a],pv[b]))]
        for i in range(5): p[5+i]=5+pv[i]
        tabs.append([sum(1<<p[w] for w in range(10) if x>>w&1) for x in range(1024)])
def side(k,dim):
    T=conv(T0,n,list(k)); m=(1<<dim)-1
    return {'C':[[t>>dim for t in T if t&m==1<<j] for j in range(dim)],'T2':[[t&m,t>>dim] for t in T if bin(t&m).count('1')==2]}
def frag(x,dim,off,sh):
    c=' '.join('%d '%len(q)+' '.join(str(mm<<sh) for mm in q) for q in x['C']); t=[]
    for km,mm in x['T2']:
        ks=[k for k in range(dim) if km>>k&1]; t+=[ks[0]+off,ks[1]+off,(mm.bit_length()-1)+sh]
    return c,len(x['T2']),' '.join(map(str,t))
def line(ka,da,kb,db):
    A=frag(side(ka,da),da,0,0); B=frag(side(kb,db),db,da,10-da)
    return A[0]+' '+B[0]+' %d '%(A[1]+B[1])+A[2]+' '+B[2]
def so8(lines):
    o=subprocess.run(['sat/so8'],input='\n'.join(lines)+'\n',capture_output=True,text=True).stdout.split('\n')
    return [list(map(int,l.split()))[:5] for l in o if l.strip()]
S=json.load(open('r273_side4.json'))
# (i) split (4,4): residue pairs, random dihedral images on each side, and swap
dep=[x for x in S if x['cls'][0]>0]; ok=0; okswap=0; N=20; nontriv=0
for _ in range(N):
    while True:
        a=random.choice(dep); b=random.choice(S)
        if a['cls'][1]+b['cls'][1]<=a['cls'][0]+b['cls'][0]: break
    ta,tb=random.choice(tabs),random.choice(tabs)
    ka2=[ta[z] for z in a['k']]; kb2=[tb[z] for z in b['k']]
    r=so8([line(a['k'],4,b['k'],4),line(ka2,4,kb2,4),line(b['k'],4,a['k'],4)])
    ok+=(r[0]==r[1]); okswap+=(r[0]==r[2]); nontriv+=(r[0][3]>0)
print('(i) split (4,4): invariance under independent dihedral maps on the two copies:',ok,'of',N,'| under swap:',okswap,'of',N,'| pairs with rank-8 classes among them:',nontriv,flush=True)
# (ii) split (3,5)
reps5=json.load(open('r278_reps5.json')); ok=0; nontriv=0
st0=json.load(open('r278_progress_0.json'))
for _ in range(N):
    Kb=random.choice(reps5); tb=random.choice(tabs); Kb2=[tb[z] for z in Kb]; ri=random.randrange(5)
    r=so8([line(R3[ri],3,Kb,5),line(R3[ri],3,Kb2,5)]); ok+=(r[0]==r[1]); nontriv+=(r[0][0]>0)
print('(ii) split (3,5): (K1 rep, K2) vs (K1 rep, sigma K2):',ok,'of',N,'| with nonzero kernel:',nontriv,flush=True)
