import json, collections, time, sys
exec(open('r98.py').read().split("\nif __name__=='__main__':")[0])
def load(fn):
    out=[]
    for ln in open(fn):
        if not ln.startswith('FP'): continue
        fp,qs=ln[2:].split('|'); out.append((fp.strip(),sorted(int(x) for x in qs.split()[1:])))
    return out
def keyname(fp):
    parts=[]
    for kv in fp.split():
        k,c=map(int,kv.split(':')); c0,c1,c2=k>>14,(k>>7)&127,k&127
        parts.append('(%d,%d,%d,%d)x%d'%(c0,c1,c2,127-c0-c1-c2,c))
    return ' '.join(parts)
t0=time.time(); table={}
for fam,fn in (('height 2','sat/h2.txt'),('even pairs','sat/h1.txt')):
    bins=collections.defaultdict(list)
    for fp,Q in load(fn): bins[fp].append(Q)
    for fp,Qs in sorted(bins.items(),key=lambda kv:-len(kv[1])):
        rep=min(Qs,key=len); st,dec,dt,last=sigma_sat(set(rep),8,1,40,'m8f')
        table[fam+' | '+keyname(fp)]=dict(hits=len(Qs),rep=rep,t1=st,h=hgamma(set(rep)))
        print(fam,'| hits',len(Qs),'| terms',len(rep),'| t=1',st,'| h',hgamma(set(rep)),'|',keyname(fp),flush=True)
        if time.time()-t0>250: break
json.dump(table,open('r110_table.json','w'))
