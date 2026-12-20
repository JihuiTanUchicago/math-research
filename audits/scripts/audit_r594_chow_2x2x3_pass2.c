/* Audit run 321 (pass 2 of checklist row 26c-21j), conjecture C594 of round 594
   (proofs/SLICE_STRENGTH_FQ_CLAUDE.md): Chow(f_T) versus R(T) for ALL nonzero
   2 x 2 x 3 tensors over F_2, formal polynomial identities, no SAT solver.
   Variables x1 x2 y1 y2 z1 z2 z3 (indices 0..6). A cubic form is a vector on the
   84 monomials of degree 3 (with repetition).  S = set of all products of three
   nonzero linear forms (multisets: C(129,3) = 349504).
   Decides: R(T) exactly (BFS on sums of rank-one tensors), Chow <= 1, Chow <= 2
   exactly; Chow <= 3 is NOT decided (too many pairs), so for R(T) = 4 the output
   is only Chow in {3, 4}.
   Build: gcc -O2 -o chow223 audit_r594_chow_2x2x3_pass2.c ; run: ./chow223 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128;
static int mono3[7][7][7];
static int mono2[7][7];
static u128 *S; static long nS;
static int cmp(const void*a,const void*b){u128 x=*(const u128*)a,y=*(const u128*)b;return x<y?-1:x>y;}
static int inS(u128 v){long lo=0,hi=nS-1;while(lo<=hi){long m=(lo+hi)/2;if(S[m]==v)return 1;if(S[m]<v)lo=m+1;else hi=m-1;}return 0;}
static u128 prod3(int a,int b,int c){
  unsigned q=0; /* quadratic a*b on 28 monomials */
  for(int i=0;i<7;i++)if(a>>i&1)for(int j=0;j<7;j++)if(b>>j&1)q^=1u<<mono2[i][j];
  u128 r=0;
  for(int i=0;i<7;i++)for(int j=i;j<7;j++)if(q>>mono2[i][j]&1)for(int k=0;k<7;k++)if(c>>k&1)r^=((u128)1)<<mono3[i][j][k];
  return r;}
int main(void){
  int n=0;
  for(int i=0;i<7;i++)for(int j=i;j<7;j++)mono2[i][j]=mono2[j][i]=n++;
  n=0;
  for(int i=0;i<7;i++)for(int j=i;j<7;j++)for(int k=j;k<7;k++){
    int p[6][3]={{i,j,k},{i,k,j},{j,i,k},{j,k,i},{k,i,j},{k,j,i}};
    for(int t=0;t<6;t++)mono3[p[t][0]][p[t][1]][p[t][2]]=n; n++;}
  if(n!=84)return 1;
  S=malloc(sizeof(u128)*400000);
  for(int a=1;a<128;a++)for(int b=a;b<128;b++)for(int c=b;c<128;c++)S[nS++]=prod3(a,b,c);
  qsort(S,nS,sizeof(u128),cmp);
  long d=1;for(long i=1;i<nS;i++)if(S[i]!=S[i-1])d++;
  printf("products of three linear forms: %ld, distinct: %ld\n",nS,d);
  /* tensors: bit (i*2+j)*3+k for x_i y_j z_k ; polynomial of T */
  static u128 poly[4096]; static int R[4096];
  for(int T=0;T<4096;T++){u128 r=0;for(int i=0;i<2;i++)for(int j=0;j<2;j++)for(int k=0;k<3;k++)
     if(T>>((i*2+j)*3+k)&1)r^=((u128)1)<<mono3[i][2+j][4+k];poly[T]=r;R[T]=-1;}
  /* rank one tensors */
  int r1[64],nr1=0;
  for(int a=1;a<4;a++)for(int b=1;b<4;b++)for(int c=1;c<8;c++){int T=0;
    for(int i=0;i<2;i++)for(int j=0;j<2;j++)for(int k=0;k<3;k++)if((a>>i&1)&&(b>>j&1)&&(c>>k&1))T|=1<<((i*2+j)*3+k);
    r1[nr1++]=T;}
  R[0]=0;int changed=1;
  for(int lev=0;changed;lev++){changed=0;for(int T=0;T<4096;T++)if(R[T]==lev)for(int t=0;t<nr1;t++){int U=T^r1[t];if(R[U]<0){R[U]=lev+1;changed=1;}}}
  /* consistency: every rank-one tensor polynomial is a product */
  for(int t=0;t<nr1;t++)if(!inS(poly[r1[t]])){printf("BUG\n");return 1;}
  static int chow[4096]; /* 1, 2, or 3 meaning >= 3 */
  for(int T=1;T<4096;T++)chow[T]=inS(poly[T])?1:3;
  for(long i=0;i<nS;i++){ if(i&&S[i]==S[i-1])continue;
    for(int T=1;T<4096;T++)if(chow[T]==3&&inS(poly[T]^S[i]))chow[T]=2;}
  long cnt[6][4];memset(cnt,0,sizeof cnt);
  for(int T=1;T<4096;T++)cnt[R[T]][chow[T]]++;
  for(int r=1;r<6;r++)for(int c=1;c<4;c++)if(cnt[r][c])printf("R = %d, Chow %s %d: %ld tensors\n",r,c==3?">=":"=",c,cnt[r][c]);
  long bad=0;for(int T=1;T<4096;T++){if(R[T]<=3&&chow[T]!=R[T])bad++;if(R[T]>=4&&chow[T]!=3)bad++;}
  printf("violations of 'Chow = R for R <= 3, Chow >= 3 for R >= 4': %ld\n",bad);
  return 0;}
