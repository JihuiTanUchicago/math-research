/* Audit run 295 (pass 2 of row 26c-2): complete search for Q >= 3 of the polarized Segre tensor (R190)
   and of <2,2,2> (R191) over F_4 and F_5 (new fields; pass 1 did F_2, F_3), by a method that uses no step
   of the proof (no normalisation of the kernel k):
   <3> <= T  iff  there are x_1,x_2,x_3 in F^4, a line k in F^4 (output space) and z_1,z_2,z_3 with
   T(x_i,z_j) in k for i != j and T(x_j,z_j), j=1..3, independent modulo k.
   x_i may be scaled (z_i scaled inversely) and the triple reordered, so x runs over unordered triples of
   projective points. For fixed (x,k): Z_j = {z : T(x_i,z) in k, i != j}, U_j = T(x_j,Z_j) mod k in F^4/k;
   independent representatives exist iff Rado's condition dim(sum_{j in J} U_j) >= |J| holds for all J.
   Controls: same code with pairs (Q >= 2, must be found), and the unit tensor <4> (Q >= 3 must be found);
   q = 2, 3 must give 0 as in pass 1.
   gcc -O2 -o seg2 audit_segre_subrank_pass2.c && ./seg2 */
#include <stdio.h>
#include <string.h>
static int q, ad[8][8], ml[8][8], inv[8], ng[8];
static void field(int Q){ q=Q; int a,b;
  if(Q==4){ int m4[4][4]={{0,0,0,0},{0,1,2,3},{0,2,3,1},{0,3,1,2}};
    for(a=0;a<4;a++)for(b=0;b<4;b++){ad[a][b]=a^b; ml[a][b]=m4[a][b];} for(a=0;a<4;a++)ng[a]=a; }
  else for(a=0;a<Q;a++){ ng[a]=(Q-a)%Q; for(b=0;b<Q;b++){ad[a][b]=(a+b)%Q; ml[a][b]=(a*b)%Q;} }
  for(a=1;a<Q;a++)for(b=1;b<Q;b++) if(ml[a][b]==1) inv[a]=b; }
/* row reduce m (R x C), return rank; if piv != NULL store pivot columns */
static int rref(int m[][4], int R, int C, int *piv){ int r=0,c,i,j;
  for(c=0;c<C && r<R;c++){ int p=-1; for(i=r;i<R;i++) if(m[i][c]){p=i;break;} if(p<0) continue;
    if(p!=r) for(j=0;j<C;j++){int t=m[p][j];m[p][j]=m[r][j];m[r][j]=t;}
    int iv=inv[m[r][c]]; for(j=0;j<C;j++) m[r][j]=ml[m[r][j]][iv];
    for(i=0;i<R;i++) if(i!=r && m[i][c]){ int f=ng[m[i][c]]; for(j=0;j<C;j++) m[i][j]=ad[m[i][j]][ml[f][m[r][j]]]; }
    if(piv) piv[r]=c; r++; }
  return r; }
static int T[4][4][4];
static int pts[700][4], np;
static void mkpts(void){ np=0; int v[4],i; int N=q*q*q*q,c;
  for(c=1;c<N;c++){ int t=c; for(i=0;i<4;i++){v[i]=t%q;t/=q;} for(i=0;i<4;i++) if(v[i]) break; if(v[i]!=1) continue;
    memcpy(pts[np++],v,sizeof v);} }
static int Sx[700][4][4]; /* Sx[p][o][z] = sum_x T[x][z][o] pts[p][x] */
/* L[i] : 3x4 matrix z -> T(x_i,z) mod k */
static int test(int n, int *xi, int kp){ int L[3][3][4]; int i,j,o,z,s; int *k=pts[kp]; int t; for(t=0;t<4;t++) if(k[t]) break;
  for(i=0;i<n;i++){ int r=0; for(o=0;o<4;o++){ if(o==t) continue; for(z=0;z<4;z++)
      L[i][r][z]=ad[Sx[xi[i]][o][z]][ng[ml[k[o]][Sx[xi[i]][t][z]]]]; r++; } }
  int U[3][4][4], du[3];
  for(j=0;j<n;j++){ int m[6][4]; int R=0; for(i=0;i<n;i++) if(i!=j) for(s=0;s<3;s++){ memcpy(m[R++],L[i][s],sizeof(int)*4); }
    int piv[4]; int rk=rref(m,R,4,piv); int isp[4]={0,0,0,0}; for(i=0;i<rk;i++) isp[piv[i]]=1;
    int nb=0; /* kernel basis vectors -> images under L[j] */
    for(z=0;z<4;z++) if(!isp[z]){ int w[4]={0,0,0,0}; w[z]=1; for(i=0;i<rk;i++) w[piv[i]]=ng[m[i][z]];
      for(s=0;s<3;s++){ int a=0,c; for(c=0;c<4;c++) a=ad[a][ml[L[j][s][c]][w[c]]]; U[j][nb][s]=a; } U[j][nb][3]=0; nb++; }
    int tmp[4][4]; memcpy(tmp,U[j],sizeof tmp); du[j]=rref(tmp,nb,3,NULL); memcpy(U[j],tmp,sizeof tmp);
    if(du[j]==0) return 0; }
  /* Rado: all unions */
  int J; for(J=1;J<(1<<n);J++){ int m[12][4]; int R=0,c=0; for(j=0;j<n;j++) if(J>>j&1){ c++; for(i=0;i<du[j];i++) memcpy(m[R++],U[j][i],sizeof(int)*4);} 
    if(c<2) continue; int mm[12][4]; memcpy(mm,m,sizeof mm); if(rref(mm,R,3,NULL)<c) return 0; }
  return 1; }
static void run(const char *name, int Q){ field(Q); mkpts(); int p,o,z,x,a,b,c,kp; long long c2=0,c3=0,n2=0,n3=0;
  for(p=0;p<np;p++) for(o=0;o<4;o++) for(z=0;z<4;z++){ int s=0; for(x=0;x<4;x++) s=ad[s][ml[T[x][z][o]][pts[p][x]]]; Sx[p][o][z]=s; }
  int xi[3];
  for(a=0;a<np;a++) for(b=a+1;b<np;b++){ xi[0]=a; xi[1]=b; for(kp=0;kp<np;kp++){ n2++; c2+=test(2,xi,kp);} }
  for(a=0;a<np;a++) for(b=a+1;b<np;b++) for(c=b+1;c<np;c++){ xi[0]=a; xi[1]=b; xi[2]=c; for(kp=0;kp<np;kp++){ n3++; c3+=test(3,xi,kp);} }
  printf("%-16s q=%d: ({x1,x2};k) tested %lld, with a <2>-type solution %lld ; ({x1,x2,x3};k) tested %lld, giving <3>: %lld\n",name,Q,n2,c2,n3,c3); fflush(stdout); }
int main(void){ int Qs[4]={2,3,4,5}; int f,r,s,i;
  for(f=0;f<4;f++){
    memset(T,0,sizeof T); /* Segre: x=(a1,a2,b1,b2), z=(d1,d2,c1,c2), out(r,s)=a_r c_s + d_r b_s */
    for(r=0;r<2;r++)for(s=0;s<2;s++){ T[r][2+s][2*r+s]=1; T[2+s][r][2*r+s]=1; } run("polarized Segre",Qs[f]);
    memset(T,0,sizeof T); /* <2,2,2>: x=(a,b), z=(c,d), out(r,s)=a_r c_s + b_r d_s */
    for(r=0;r<2;r++)for(s=0;s<2;s++){ T[r][s][2*r+s]=1; T[2+r][2+s][2*r+s]=1; } run("<2,2,2>",Qs[f]);
    if(f<3){ memset(T,0,sizeof T); for(i=0;i<4;i++) T[i][i][i]=1; run("control <4>",Qs[f]); }
  } return 0; }
