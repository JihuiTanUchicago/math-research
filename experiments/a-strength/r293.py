import sys,json,random,subprocess
exec(open('r274.py').read().split("\nif __name__=='__main__'")[0])
S=side4(); random.seed(293); dep=[x for x in S if x['cls'][0]>0]; prs=[]
while len(prs)<20:
    a=random.choice(dep); b=random.choice(S)
    if a['cls'][1]+b['cls'][1]<=a['cls'][0]+b['cls'][0]: prs.append((a,b))
inp='\n'.join(soline(pair(a,b)) for a,b in prs)+'\n'
A=subprocess.run(['sat/so8'],input=inp,capture_output=True,text=True).stdout; B=subprocess.run(['sat/soN8'],input=inp,capture_output=True,text=True).stdout
print('soN (NK=8, NF=12) vs so8 on 20 residue pairs: identical output:',A==B,'| lines',len(A.strip().split('\n')))
