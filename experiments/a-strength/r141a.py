import subprocess
def tensor(nv,edges):
    ne=len(edges); return ne+nv,sorted((1<<k)|(1<<(ne+v))|(1<<(ne+w)) for k,(v,w) in enumerate(edges))
for name,nv,ed in (('K2',2,[(0,1)]),('P3',3,[(0,1),(1,2)]),('K3',3,[(0,1),(1,2),(0,2)])):
    n,C=tensor(nv,ed)
    for k in (1,2):
        a=subprocess.run(['sat/kgen',str(n),str(k),'0','x']+list(map(str,C)),capture_output=True,text=True)
        b=subprocess.run(['sat/kind2',str(n),str(k)]+list(map(str,C)),capture_output=True,text=True)
        print(name,'n',n,'k',k,'kgen:',len([l for l in a.stdout.split('\n') if l.strip()]),'| kind2:',b.stderr.strip())
n,C=tensor(5,[(0,1),(1,2),(2,3),(3,4),(4,0),(0,2)]); open('r141_house.txt','w').write(' '.join(map(str,C)))
for k in (1,2,3):
    b=subprocess.run(['sat/kind2',str(n),str(k)]+list(map(str,C)),capture_output=True,text=True); print('house k',k,b.stderr.strip()); open('r141_k%d.txt'%k,'w').write(b.stdout)
