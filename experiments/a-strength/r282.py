import sys,json,time,os,collections,io,contextlib,subprocess,random
MYARGV=list(sys.argv)
with contextlib.redirect_stdout(io.StringIO()): exec(open('r280b.py').read().split("# side 1")[0])
t0=time.time()
def classes(K):
    Sp=set(span(list(K))); reps=sorted(set(min(z^s for s in Sp) for z in range(1,1024))-{0}); return Sp,reps
def quads(K,x1,x2):
    T=conv(T0,n,list(K)+[x1,x2]); return [[t>>3 for t in T if t&7==1<<j] for j in range(3)]
sh=lambda m: (m&3)|((m>>2)<<7)
fmt=lambda C: ' '.join('%d '%len(c)+' '.join(map(str,c)) for c in C)
if not os.path.exists('r282_side2.txt'):
    l1=[]; k1s=[]; l2=[]; k2s=[]
    for ri,K in enumerate(R3):
        Sp,cl=classes(K); red=lambda z: min(z^s for s in Sp); cs=set(cl)
        st=[m for m in G if all(app(m,f) in Sp for f in K)]
        tab=[{x:red(app(m,x)) for x in cl} for m in st]
        subs=set()
        for a in cl:
            for b in cl:
                if a<b: subs.add(tuple(sorted((a,b,red(a^b)))))
        seen=set(); orb=[]
        for X in sorted(subs):
            if X in seen: continue
            orb.append(X)
            for tb in tab: seen.add(tuple(sorted(tb[z] for z in X)))
        for X in orb: l1.append(fmt(quads(K,X[0],X[1]))); k1s.append([ri,X[0],X[1]])
        for a in cl:
            for b in cl:
                if a!=b:
                    l2.append(fmt([[sh(m) for m in c] for c in quads(K,a,b)])); k2s.append([ri,a,b])
        print('rep',ri,'subspaces',len(subs),'orbits',len(orb),'| t=%.0f'%(time.time()-t0),flush=True)
    open('r282_side1.txt','w').write('%d\n'%len(l1)+'\n'.join(l1)+'\n'); open('r282_side2.txt','w').write('%d\n'%len(l2)+'\n'.join(l2)+'\n')
    json.dump(k1s,open('r282_keys1.json','w')); json.dump(k2s,open('r282_keys2.json','w'))
k1s=json.load(open('r282_keys1.json')); k2s=json.load(open('r282_keys2.json'))
print('side 1 entries',len(k1s),'| side 2 entries',len(k2s),'| pairs',len(k1s)*len(k2s),'| t=%.0f'%(time.time()-t0),flush=True)
if len(MYARGV)>1 and MYARGV[1]=='validate':
    # generic check on 6 pairs: 3 random + 3 hits if available
    exec(open('r274.py').read().split("\nif __name__=='__main__'")[0].split("def so8")[0])
    T20=set(T0)|{t<<10 for t in T0}; random.seed(282)
    l1=open('r282_side1.txt').read().split('\n')[1:]; l2=open('r282_side2.txt').read().split('\n')[1:]
    def one(a,b):
        open('r282_t1.txt','w').write('1\n'+l1[a]+'\n'); open('r282_t2.txt','w').write('1\n'+l2[b]+'\n')
        o=subprocess.run(['sat/fo332','r282_t1.txt','r282_t2.txt','0','1'],capture_output=True,text=True).stdout
        hit=any(l.startswith('HIT ') for l in o.split('\n'))
        ri,x1,x2=k1s[a]; rj,y1,y2=k2s[b]; g=list(R3[ri])+[z<<10 for z in R3[rj]]+[x1|(y1<<10),x2|(y2<<10)]
        NB=complete(g,20); inv=invert(NB,20); img=[{1<<q for q in range(20) if inv[w]>>q&1} for w in range(20)]; T=set()
        for mono in T20:
            P={0}
            for w in range(20):
                if mono>>w&1: P=pm(P,img[w])
            T^=P
        Pg=P8([{t&~255 for t in T if t&255==1<<k} for k in range(8)],[t for t in T if bin(t&255).count('1')==2])
        r=fo8([Pg.line()])[0]; return hit,r[0],r[1]
    ok=0; tests=[(random.randrange(len(k1s)),random.randrange(len(k2s))) for _ in range(4)]
    if os.path.exists('r282_h0.txt'):
        hl=[l.split() for l in open('r282_h0.txt') if l.startswith('HIT')][:400]
        tests+=[(int(l[1]),int(l[2])) for l in random.sample(hl,min(4,len(hl)))]
    for a,b in tests:
        hit,kd,nr=one(a,b); ok+=(hit==(nr>0)); print('   pair',a,b,'fo332 HIT',hit,'| generic fo8: kernel dim',kd,'rank-8 elements',nr,flush=True)
    print('validation: consistent on',ok,'of',len(tests))
