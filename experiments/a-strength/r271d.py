import sys,time,os
exec(open('r271.py').read().split("\nif __name__=='__main__'")[0])
random.seed(5); K3=rd('r242_C5_k3.txt')
g0=list(reps[0])+[x<<10 for x in K2]; print('split case (expect 21504 admissible):',fo7([g0]))
gs=[]
for _ in range(60):
    k1=random.choice(K3); k2=random.choice(K3); S1=set(span(list(k1))); S2=set(span(list(k2)))
    x=random.choice([z for z in range(1,1024) if z not in S1]); yv=random.choice([z for z in range(1,1024) if z not in S2])
    gs.append(list(k1)+[z<<10 for z in k2]+[x|(yv<<10)])
t0=time.time(); lines=[quadlines(g) for g in gs]; t1=time.time()
o=subprocess.run(['sat/fo7'],input='\n'.join(lines)+'\n',capture_output=True,text=True).stdout.split('\n'); t2=time.time()
print('python conversion %.3f s per killer | fo7 %.4f s per killer'%((t1-t0)/60,(t2-t1)/60),'| results',sorted(collections.Counter(l for l in o if l.strip()).items()))
