import sys,json,time,os,itertools,collections,random,subprocess
MYSRC=open("r274c.py").read(); MYARGV=list(sys.argv)
exec(MYSRC.split("ps=[]")[0]); exec("def darb8"+MYSRC.split("def darb8")[1].split("random.seed(1)")[0])
t0=time.time()
if not os.path.exists('r275_list.json'):
    ps=[]
    for s in (0,1): ps+=[p for p in json.load(open('r274_progress_%d.json'%s))['passing'] if p[0]!='flag']
    lines=[soline(pair(S[i],S[j])) for i,j,_ in ps]
    o=subprocess.run(['sat/so8'],input='\n'.join(lines)+'\n',capture_output=True,text=True,env=dict(os.environ,SO8ALL='1')).stdout.split('\n')
    L=[]
    for (i,j,_),l in zip(ps,[x for x in o if x.strip()]):
        r=list(map(int,l.split())); L+= [[i,j,c] for c in r[6:]]
    json.dump({'list':L,'done':0,'res':{}},open('r275_list.json','w'))
st=json.load(open('r275_list.json')); L=st['list']
bd=sum(1 for i,j,c in L if all(not (k<4<=l) for (k,l) in IDX8 if code2B(c)[k]>>l&1))
print('pairs with passing classes:',len(set((i,j) for i,j,c in L)),'| passing rank-8 arrangements (all Z-members):',len(L),'| block diagonal:',bd,'| killers involved:',len(set(x for i,j,c in L for x in (i,j))),'| classes',sorted(collections.Counter(tuple(S[x]['cls']) for i,j,c in L for x in (i,j)).items()),flush=True)
budget=float(MYARGV[1]) if len(MYARGV)>1 else 100
while st['done']<len(L) and time.time()-t0<budget:
    chunk=L[st['done']:st['done']+10]
    res=batchN([inst(i,j,c)[0] for i,j,c in chunk],'r275',30,8)
    for r in res: st['res'][r]=st['res'].get(r,0)+1
    st['done']+=len(chunk); json.dump(st,open('r275_list.json','w'))
print('exact SAT: done',st['done'],'of',len(L),st['res'],'| t=%.0f'%(time.time()-t0))
