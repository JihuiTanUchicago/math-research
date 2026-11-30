// independent forward RUP checker: rup file.cnf proof.txt  -> prints VERIFIED or FAILED at clause k
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct {int *a; int n, cap;} vec;
static void push(vec*v,int x){ if(v->n==v->cap){v->cap=v->cap?v->cap*2:8; v->a=(int*)realloc(v->a,sizeof(int)*v->cap);} v->a[v->n++]=x;}
static int nv; static vec lits; static vec cstart; static vec *occ; static signed char *val; static int *trail; static int nt;
#define IDX(l) ((l)>0?2*(l):2*(-(l))+1)
static int tv(int l){ int v=val[abs(l)]; return l>0?v:-v; }
static void assign(int l){ val[abs(l)]=l>0?1:-1; trail[nt++]=l; }
// two-watched-literal propagation; watches stored in occ[IDX(lit)] = clauses watching lit ; first two literals of a clause are watched
static int propagate(int from){
  int q=from;
  while(q<nt){ int p=trail[q++]; int fl=-p; vec*ws=&occ[IDX(fl)]; int i=0,j=0;
    while(i<ws->n){ int c=ws->a[i++]; int s=cstart.a[c], e=cstart.a[c+1]; int*L=lits.a+s; int sz=e-s;
      if(sz==1){ ws->a[j++]=c; if(tv(L[0])==-1){ while(i<ws->n) ws->a[j++]=ws->a[i++]; ws->n=j; return 1;} continue; }
      if(L[0]==fl){ L[0]=L[1]; L[1]=fl; }
      if(tv(L[0])==1){ ws->a[j++]=c; continue; }
      int k; for(k=2;k<sz;k++) if(tv(L[k])!=-1){ L[1]=L[k]; L[k]=fl; push(&occ[IDX(L[1])],c); break; }
      if(k<sz) continue;
      ws->a[j++]=c;
      if(tv(L[0])==-1){ while(i<ws->n) ws->a[j++]=ws->a[i++]; ws->n=j; return 1; }
      assign(L[0]);
    }
    ws->n=j;
  }
  return 0;
}
static int nclauses=0; static int conflict0=0; static int base=0;
static void addclause(int*l,int n){   // dedupe, drop tautologies
  int m=0; static int buf[1<<16];
  for(int i=0;i<n;i++){ int d=0; for(int j=0;j<m;j++){ if(buf[j]==l[i]) d=1; if(buf[j]==-l[i]) return; } if(!d) buf[m++]=l[i]; }
  if(m==0){ conflict0=1; return; }
  // order: put non-false literals first (w.r.t. the permanent level-0 assignment)
  int a=0; for(int i=0;i<m;i++) if(tv(buf[i])!=-1){ int t=buf[a]; buf[a]=buf[i]; buf[i]=t; a++; }
  int c=nclauses++; for(int i=0;i<m;i++) push(&lits,buf[i]); push(&cstart,lits.n);
  if(a==0){ conflict0=1; return; }
  if(m==1){ push(&occ[IDX(buf[0])],c); if(tv(buf[0])==0){ assign(buf[0]); } return; }
  push(&occ[IDX(buf[0])],c); push(&occ[IDX(buf[1])],c);
  if(a==1 && tv(buf[0])==0) assign(buf[0]);
}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); int nc; char line[1024];
  for(;;){ int ch=fgetc(f); if(ch=='c'){ if(!fgets(line,1024,f)) return 2; continue;} if(ch=='p'){ if(fscanf(f," cnf %d %d",&nv,&nc)!=2) return 2; break; } }
  occ=(vec*)calloc(2*nv+4,sizeof(vec)); val=(signed char*)calloc(nv+2,1); trail=(int*)malloc(sizeof(int)*(nv+2)); push(&cstart,0);
  static int cl[1<<16]; int n=0,x;
  while(fscanf(f,"%d",&x)==1){ if(x){ cl[n++]=x; } else { addclause(cl,n); n=0; } }
  fclose(f);
  if(!conflict0 && propagate(0)) conflict0=1;
  base=nt;
  FILE*g=fopen(argv[2],"r"); long k=0; n=0; int sawempty=0;
  while(!conflict0 && fscanf(g,"%d",&x)==1){
    if(x){ cl[n++]=x; continue; }
    k++;
    // RUP check: assume negation of the clause, propagate, expect conflict
    int save=nt; int confl=0;
    for(int i=0;i<n && !confl;i++){ int t=tv(cl[i]); if(t==1){ confl=1; } else if(t==0) assign(-cl[i]); }
    if(!confl) confl=propagate(save);
    for(int i=nt-1;i>=save;i--) val[abs(trail[i])]=0; nt=save;
    if(!confl){ printf("FAILED at proof clause %ld (size %d)\n",k,n); return 1; }
    if(n==0){ sawempty=1; break; }
    { int before=nt; addclause(cl,n); if(!conflict0 && propagate(before)) conflict0=1; }
    n=0;
  }
  if(conflict0||sawempty){ printf("VERIFIED UNSAT (%ld proof clauses)\n",k); return 0; }
  printf("FAILED: proof ended without the empty clause\n"); return 1;
}
