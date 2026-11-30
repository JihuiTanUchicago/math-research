import sys,json,time,os,collections,subprocess
MYARGV=list(sys.argv)
exec(open('r251.py').read().split("k3=collections.Counter()")[0])
exec("def conv"+open('r246.py').read().split("def conv")[1].split("def solve_aff")[0])
shard=int(MYARGV[1]); budget=float(MYARGV[2]); t0=time.time()
v=lambda *a: sum(1<<i for i in a)
R3=[[v(0),v(7),v(9)],[v(0,5),v(7),v(9)],[v(0,5,6),v(7),v(9)],[v(5),v(6),v(8)],[v(5),v(6,7),v(8)]]
def side(k,dim):
    T=conv(T0,n,list(k)); m=(1<<dim)-1
    return {'C':[[t>>dim for t in T if t&m==1<<j] for j in range(dim)],'T2':[[t&m,t>>dim] for t in T if bin(t&m).count('1')==2]}
def frag(x,dim,off,sh):
    c=' '.join('%d '%len(q)+' '.join(str(mm<<sh) for mm in q) for q in x['C']); t=[]
    for km,mm in x['T2']:
        ks=[k for k in range(dim) if km>>k&1]; t+=[ks[0]+off,ks[1]+off,(mm.bit_length()-1)+sh]
    return c,len(x['T2']),' '.join(map(str,t))
A=[frag(side(k,3),3,0,0) for k in R3]
S5=json.load(open('r278_side5_%d.json'%shard))
fn='r278_progress_%d.json'%shard
st=json.load(open(fn)) if os.path.exists(fn) else {'next':0,'pairs':0,'rank8pairs':0,'rank8':0,'pass':0,'flags':[],'passing':[]}
while st['next']<len(S5) and time.time()-t0<budget:
    idxs=list(range(st['next'],min(st['next']+400,len(S5)))); lines=[]; keys=[]
    for q in idxs:
        B=frag(S5[q],5,3,7)
        for a in range(5):
            lines.append(A[a][0]+' '+B[0]+' %d '%(A[a][1]+B[1])+A[a][2]+' '+B[2]); keys.append((a,q))
    o=[l for l in subprocess.run(['sat/so8'],input='\n'.join(lines)+'\n',capture_output=True,text=True).stdout.split('\n') if l.strip()]
    assert len(o)==len(lines)
    for (a,q),l in zip(keys,o):
        r=list(map(int,l.split())); st['pairs']+=1
        if r[2]<0: st['flags'].append([a,q,r[0],r[1]]); continue
        if r[3]>0: st['rank8pairs']+=1; st['rank8']+=r[3]
        if r[4]>0: st['pass']+=r[4]; st['passing'].append([a,q,r[4]])
    st['next']=idxs[-1]+1; json.dump(st,open(fn,'w'))
print('shard',shard,'dim-5 reps done',st['next'],'of',len(S5),'| pairs',st['pairs'],'| pairs with rank-8',st['rank8pairs'],'| classes tested',st['rank8'],'| passes',st['pass'],'in',len(st['passing']),'pairs | flagged',len(st['flags']),st['flags'][:4],'| t=%.0f'%(time.time()-t0))
