import sys,json,time,os,collections,subprocess
MYARGV=list(sys.argv)
shard=int(MYARGV[1]); budget=float(MYARGV[2]); t0=time.time()
S=json.load(open('r273_side4.json')); reps=json.load(open('r274_reps.json'))
def frag(x,off,sh):
    c=' '.join('%d '%len(q)+' '.join(str(m<<sh) for m in q) for q in x['C'])
    t=[]
    for km,m in x['T2']:
        ks=[k for k in range(4) if km>>k&1]; t+=[ks[0]+off,ks[1]+off,(m.bit_length()-1)+sh]
    return c,len(x['T2']),' '.join(map(str,t))
A={i:frag(S[i],0,0) for i in reps}; Bf={i:frag(S[i],4,6) for i in reps}
cl=lambda i: S[i]['cls']
fn='r277_progress_%d.json'%shard
st=json.load(open(fn)) if os.path.exists(fn) else {'next':0,'pairs':0,'rank8pairs':0,'rank8':0,'pass':0,'flag':0,'bad':[],'byclass':{}}
rows=list(range(shard,len(reps),2))
while st['next']<len(rows) and time.time()-t0<budget:
    ai=rows[st['next']]; i=reps[ai]; js=[j for j in reps[ai:] if not (cl(i)[1]+cl(j)[1]<=cl(i)[0]+cl(j)[0] and not (cl(i)[0]==0 and cl(j)[0]==0))]
    lines=[A[i][0]+' '+Bf[j][0]+' %d '%(A[i][1]+Bf[j][1])+A[i][2]+' '+Bf[j][2] for j in js]
    if lines:
        o=[l for l in subprocess.run(['sat/so8'],input='\n'.join(lines)+'\n',capture_output=True,text=True).stdout.split('\n') if l.strip()]
        assert len(o)==len(lines)
        for j,l in zip(js,o):
            r=list(map(int,l.split())); st['pairs']+=1
            if r[2]<0: st['flag']+=1; st['bad'].append(['flag',i,j]); continue
            if r[3]>0:
                st['rank8pairs']+=1; st['rank8']+=r[3]; key=str((cl(i),cl(j))); st['byclass'][key]=st['byclass'].get(key,0)+1
                if not (cl(i)[0]==0 and cl(j)[0]==0): st['bad'].append(['rank8-outside-residue',i,j])
            if r[4]>0: st['pass']+=r[4]; st['bad'].append(['pass',i,j,r[5]])
    st['next']+=1; json.dump(st,open(fn,'w'))
print('shard',shard,'rows done',st['next'],'of',len(rows),'| pairs',st['pairs'],'| pairs with rank-8 elements',st['rank8pairs'],st['byclass'],'| classes tested',st['rank8'],'| second-order passes',st['pass'],'| flags',st['flag'],'| anomalies',st['bad'][:5],'| t=%.0f'%(time.time()-t0))
