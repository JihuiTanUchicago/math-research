import sys,json,time,os,collections,io,contextlib,subprocess,random
with contextlib.redirect_stdout(io.StringIO()): exec(open('r282.py').read().split("if not os.path.exists('r282_side2.txt'):")[0])
random.seed(290); l2=open('r282_side2.txt').read().split('\n')[1:-1]
hitb=set()
for fn in ('r282_h0.txt','r282_h1.txt'):
    for l in open(fn):
        if l.startswith('HIT '): hitb.add(int(l.split()[2]))
smp=random.sample(range(len(l2)),250)+random.sample(sorted(hitb),50)
open('r290_s2.txt','w').write('%d\n'%len(smp)+'\n'.join(l2[q] for q in smp)+'\n')
k1s=json.load(open('r282_keys1.json')); hita=set()
for fn in ('r282_h0.txt','r282_h1.txt'):
    for l in open(fn):
        if l.startswith('HIT '): hita.add(int(l.split()[1]))
same=0; N=20; nh=0
for t in range(N):
    if t<8: ri,x1,x2=k1s[random.choice(sorted(hita))]
    else:
        ri=random.randrange(5); Sp,cl=classes(R3[ri]); x1,x2=random.sample(cl,2)
    K=R3[ri]; Sp,cl=classes(K); red=lambda z: min(z^s for s in Sp)
    st=[m for m in G if all(app(m,f) in Sp for f in K)]; m=random.choice(st)
    y1,y2=red(app(m,x1)),red(app(m,x2))
    out=[]
    for (a,b) in ((x1,x2),(y1,y2)):
        open('r290_s1.txt','w').write('1\n'+fmt(quads(K,a,b))+'\n')
        o=subprocess.run(['sat/fo332','r290_s1.txt','r290_s2.txt','0','1'],capture_output=True,text=True).stdout.strip().split('\n')
        out.append((o[-1],sorted(l.split()[2] for l in o if l.startswith('HIT '))))
    same+=(out[0]==out[1]); nh+=('HITS 0' not in out[0][0])
print('(3,3,2) invariance under random stabilizer elements acting on X: identical fo332 results (summary and hit positions) in',same,'of',N,'| cases with hits:',nh)
