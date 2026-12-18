/* Audit run 271 (item 21, pass 2): the algorithm of R019 executed exactly for d = 6, t = 1:
   all 2^30 ordered pairs (A, B) of elements of Lambda^2 F_2^6, products in Lambda^4 F_2^6.
   Output: for each Q (15 bits) whether sigma(Q) <= 1, tabulated by the rank of the dual
   2-form (Q = sum of e_S, S a 4-set, corresponds to sum of e*_{complement of S}) and by the
   dimension of the span of the triple contractions (R018).
   Build: gcc -O2 -o /tmp/p1 audit_paper_I_pass2.c && /tmp/p1 */
#include <stdio.h>
#include <string.h>
static int pidx[6][6]; static int pa[15], pb[15];
static unsigned short T[15][32768]; static unsigned char reach[32768];
static int rank6(int q){ unsigned r[6]={0}; for(int k=0;k<15;k++) if(q>>k&1){ r[pa[k]]|=1u<<pb[k]; r[pb[k]]|=1u<<pa[k]; }
  int rk=0; for(int c=0;c<6;c++){ int p=-1; for(int i=rk;i<6;i++) if(r[i]>>c&1){p=i;break;} if(p<0) continue;
    unsigned t=r[p]; r[p]=r[rk]; r[rk]=t; for(int i=0;i<6;i++) if(i!=rk && (r[i]>>c&1)) r[i]^=r[rk]; rk++; } return rk; }
static int suppdim(int q){ /* q indexed by complement pair; 4-set S = complement of pair k */
  unsigned v[20]; int nv=0;
  for(int b=0;b<6;b++) for(int c=b+1;c<6;c++) for(int d=c+1;d<6;d++){ unsigned x=0;
    for(int a=0;a<6;a++){ if(a==b||a==c||a==d) continue; int m=(1<<a)|(1<<b)|(1<<c)|(1<<d); int comp=63^m;
      int i=__builtin_ctz(comp), j=31-__builtin_clz(comp); if(q>>pidx[i][j]&1) x^=1u<<a; } v[nv++]=x; }
  int rk=0; for(int c=0;c<6;c++){ int p=-1; for(int i=rk;i<nv;i++) if(v[i]>>c&1){p=i;break;} if(p<0) continue;
    unsigned t=v[p]; v[p]=v[rk]; v[rk]=t; for(int i=0;i<nv;i++) if(i!=rk && (v[i]>>c&1)) v[i]^=v[rk]; rk++; } return rk; }
int main(void){ int k=0; for(int i=0;i<6;i++) for(int j=i+1;j<6;j++){ pidx[i][j]=pidx[j][i]=k; pa[k]=i; pb[k]=j; k++; }
  for(int i=0;i<15;i++) for(int B=0;B<32768;B++){ unsigned short p=0; for(int j=0;j<15;j++) if(B>>j&1){
      int mi=(1<<pa[i])|(1<<pb[i]), mj=(1<<pa[j])|(1<<pb[j]); if(mi&mj) continue; int comp=63^(mi|mj);
      p^=1u<<pidx[__builtin_ctz(comp)][31-__builtin_clz(comp)]; } T[i][B]=p; }
  for(int B=0;B<32768;B++){ unsigned short P=0; reach[0]=1; for(unsigned g=1;g<32768;g++){ int bit=__builtin_ctz(g); P^=T[bit][B]; reach[P]=1; } }
  long cnt[7][7][2]; memset(cnt,0,sizeof cnt);
  for(int q=0;q<32768;q++) cnt[rank6(q)][suppdim(q)][reach[q]]++;
  for(int r=0;r<=6;r++) for(int d=0;d<=6;d++) if(cnt[r][d][0]+cnt[r][d][1])
    printf("dual rank %d, dim of span of triple contractions %d: %ld forms, sigma <= 1 for %ld, sigma >= 2 for %ld\n", r,d,cnt[r][d][0]+cnt[r][d][1],cnt[r][d][1],cnt[r][d][0]);
  return 0; }
