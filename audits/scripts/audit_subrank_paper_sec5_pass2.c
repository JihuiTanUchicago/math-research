/* Audit run 338, pass 2 of row 26c-5g (papers/subrank_complexity.tex, Section 5, paragraph "Graph tensors").
   Exact decision of Q(T) >= 3 over F_p (p = 2, 3) for a tensor of format n1 x n2 x n3 (all <= 5), written
   from the definition of subrank, not from experiments/s24/r966_fc.py (not read).
   Reduction used: (A (x) B (x) C) T = <3> forces rank B = 3, B = g pi with pi in reduced row echelon form;
   then the condition is: rows lam_1..lam_3 of A and rows c_1..c_3 of C with
       X(c_j) lam_i = delta_ij w_i,  w_1, w_2, w_3 independent,   X(c) = [pi T_1 c, ..., pi T_n1 c]  (3 x n1).
   So enumerate pi, then triples (c_1, c_2, c_3) up to scalars, K_j = ker X(c_j), V_i = X(c_i)(K_j cap K_k),
   and ask for an independent transversal of V_1, V_2, V_3.
   Input (stdin): lines "p n1 n2 n3 m  a b c v  a b c v ..." (m entries). Output: 1 if Q >= 3, else 0.
   With argument "selftest": compares with a naive search (A, B, C in GL_3(F_2)) on random 3x3x3 tensors.
   gcc -O2 -o sec5p2 audit_subrank_paper_sec5_pass2.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int p,n1,n2,n3,T[5][5][5];
static int pw(int b,int e){int r=1;while(e--)r*=b;return r;}
static int det3(int a[3][3]){int d=a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]);d%=p;if(d<0)d+=p;return d;}
static int PI[3][5];
static int testpi(void){
  int P[5][3][5]; /* P[a] = pi T_a */
  for(int a=0;a<n1;a++)for(int r=0;r<3;r++)for(int c=0;c<n3;c++){int s=0;for(int b=0;b<n2;b++)s+=PI[r][b]*T[a][b][c];P[a][r][c]=s%p;}
  int NC=pw(p,n3),NL=pw(p,n1);
  static unsigned char K[243][243]; static int X[243][3][5]; static int list[243]; int nl=0;
  for(int ci=1;ci<NC;ci++){
    int c[5],t=ci,lead=0;for(int j=0;j<n3;j++){c[j]=t%p;t/=p;}
    for(int j=0;j<n3;j++)if(c[j]){lead=c[j];break;}
    if(lead!=1)continue;
    for(int a=0;a<n1;a++)for(int r=0;r<3;r++){int s=0;for(int j=0;j<n3;j++)s+=P[a][r][j]*c[j];X[ci][r][a]=s%p;}
    int nz=0;
    for(int li=0;li<NL;li++){int l[5],u=li;for(int a=0;a<n1;a++){l[a]=u%p;u/=p;}
      int z=1;for(int r=0;r<3&&z;r++){int s=0;for(int a=0;a<n1;a++)s+=X[ci][r][a]*l[a];if(s%p)z=0;}
      K[ci][li]=z;nz+=z;}
    if(nz<NL) list[nl++]=ci; /* X(c) = 0 gives V = 0: useless */
  }
  for(int i1=0;i1<nl;i1++)for(int i2=i1+1;i2<nl;i2++){
    int c1=list[i1],c2=list[i2]; int any=0;
    for(int li=1;li<NL;li++)if(K[c1][li]&&K[c2][li]){any=1;break;}
    if(!any)continue;
    for(int i3=i2+1;i3<nl;i3++){int c3=list[i3]; int cs[3]={c1,c2,c3};
      int V[3][243][3],nv[3]={0,0,0};
      for(int i=0;i<3;i++){int j=cs[(i+1)%3],k=cs[(i+2)%3];
        for(int li=1;li<NL;li++)if(K[j][li]&&K[k][li]){int l[5],u=li;for(int a=0;a<n1;a++){l[a]=u%p;u/=p;}
          int w[3],nzw=0;for(int r=0;r<3;r++){int s=0;for(int a=0;a<n1;a++)s+=X[cs[i]][r][a]*l[a];w[r]=s%p;nzw|=w[r];}
          if(nzw){memcpy(V[i][nv[i]],w,sizeof w);nv[i]++;}}
        if(!nv[i])break;}
      if(!nv[0]||!nv[1]||!nv[2])continue;
      for(int x=0;x<nv[0];x++)for(int y=0;y<nv[1];y++)for(int z=0;z<nv[2];z++){
        int m[3][3];for(int r=0;r<3;r++){m[r][0]=V[0][x][r];m[r][1]=V[1][y][r];m[r][2]=V[2][z][r];}
        if(det3(m))return 1;}
    }}
  return 0;
}
/* enumerate RREF 3 x n2 matrices of rank 3 */
static int rec_free(int *piv,int idx){ /* fill free entries */
  /* positions (r,b) free iff b not pivot and b > piv[r] */
  int pos[15][2],np=0;
  for(int r=0;r<3;r++)for(int b=piv[r]+1;b<n2;b++){int isp=0;for(int q=0;q<3;q++)if(piv[q]==b)isp=1;if(!isp){pos[np][0]=r;pos[np][1]=b;np++;}}
  int tot=pw(p,np);(void)idx;
  for(int t=0;t<tot;t++){memset(PI,0,sizeof PI);for(int r=0;r<3;r++)PI[r][piv[r]]=1;
    int u=t;for(int i=0;i<np;i++){PI[pos[i][0]][pos[i][1]]=u%p;u/=p;}
    if(testpi())return 1;}
  return 0;
}
static int qge3(void){
  if(n1<3||n2<3||n3<3)return 0;
  int piv[3];
  for(piv[0]=0;piv[0]<n2;piv[0]++)for(piv[1]=piv[0]+1;piv[1]<n2;piv[1]++)for(piv[2]=piv[1]+1;piv[2]<n2;piv[2]++)
    if(rec_free(piv,0))return 1;
  return 0;
}
static int naive2(void){ /* 3x3x3 over F_2, A, B, C in GL_3(F_2) */
  int G[168][3][3],ng=0;
  for(int t=0;t<512;t++){int m[3][3];for(int i=0;i<9;i++)m[i/3][i%3]=(t>>i)&1;if(det3(m)){memcpy(G[ng++],m,sizeof m);}}
  for(int a=0;a<ng;a++){int U[3][3][3];
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++){int s=0;for(int x=0;x<3;x++)s^=G[a][i][x]&T[x][j][k];U[i][j][k]=s;}
    for(int b=0;b<ng;b++){int W[3][3][3];
      for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++){int s=0;for(int x=0;x<3;x++)s^=G[b][j][x]&U[i][x][k];W[i][j][k]=s;}
      for(int c=0;c<ng;c++){int ok=1;
        for(int i=0;i<3&&ok;i++)for(int j=0;j<3&&ok;j++)for(int k=0;k<3;k++){int s=0;for(int x=0;x<3;x++)s^=G[c][k][x]&W[i][j][x];
          if(s!=(i==j&&j==k)){ok=0;break;}}
        if(ok)return 1;}}}
  return 0;
}
int main(int argc,char**argv){
  if(argc>1&&!strcmp(argv[1],"selftest")){
    srand(338);int yes=0,N=300;p=2;n1=n2=n3=3;
    for(int t=0;t<N;t++){int dens=2+rand()%6;
      for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)T[i][j][k]=(rand()%10<dens);
      int f=qge3(),g=naive2();if(f!=g){printf("MISMATCH at tensor %d: fast %d naive %d\n",t,f,g);return 1;}yes+=f;}
    printf("selftest OK: fast == naive on %d random 3x3x3 tensors over F_2 (%d with Q = 3)\n",N,yes);return 0;}
  int m;
  while(scanf("%d %d %d %d %d",&p,&n1,&n2,&n3,&m)==5){memset(T,0,sizeof T);
    for(int i=0;i<m;i++){int a,b,c,v;if(scanf("%d %d %d %d",&a,&b,&c,&v)!=4)return 2;T[a][b][c]=((v%p)+p)%p;}
    printf("%d\n",qge3());fflush(stdout);}
  return 0;
}
