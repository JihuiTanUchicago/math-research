import sys,json,time,os,collections
exec(open('r280.py').read().split("\nif __name__=='__main__'")[0])
shard=int(MYARGV[1]); budget=float(MYARGV[2]); t0=time.time()
red=json.load(open('r280_reduced.json'))[shard::2]; fn='r280_progress_%d.json'%shard
st=json.load(open(fn)) if os.path.exists(fn) else {'next':0,'rank8':0,'pass':0,'flags':[],'passing':[]}
while st['next']<len(red) and time.time()-t0<budget:
    chunk=red[st['next']:st['next']+20]; out=so8([line(a,b) for a,b in chunk])
    assert len(out)==len(chunk)
    for (a,b),o in zip(chunk,out):
        if o[2]<0: st['flags'].append([a,b]); continue
        st['rank8']+=o[3]
        if o[4]: st['pass']+=o[4]; st['passing'].append([a,b,o[4]])
    st['next']+=len(chunk); json.dump(st,open(fn,'w'))
print('shard',shard,'done',st['next'],'of',len(red),'| rank-8 classes tested',st['rank8'],'| passes',st['pass'],'in',len(st['passing']),'killers | flags',len(st['flags']),'| t=%.0f'%(time.time()-t0))
