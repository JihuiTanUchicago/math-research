import sys,time,os
exec(open('r271.py').read().split("\nif __name__=='__main__'")[0])
g=list(reps[0])+[x<<10 for x in K2]
o=subprocess.run(['sat/fo7'],input=quadlines(g)+'\n',capture_output=True,text=True,timeout=20,env=dict(os.environ,FO7DBG='1')).stdout.split('\n')
cd={int(l.split()[1]):int(l.split()[3]) for l in o if l.startswith('u ')}
G=Gen(g); diff=[(u,cd[u],G.first(u,cap=0)[1]) for u in range(1,128) if cd[u]!=G.first(u,cap=0)[1]]
print('differences (u, C, python):',diff[:20],len(diff))
