// compact CDCL SAT solver.  usage: cdcl file.cnf [time_limit_seconds]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <unistd.h>
#include <sys/wait.h>
typedef struct {int *a; int n, cap;} vec;
static void push(vec*v,int x){ if(v->n==v->cap){v->cap=v->cap?v->cap*2:4; v->a=(int*)realloc(v->a,sizeof(int)*v->cap);} v->a[v->n++]=x;}
static FILE*PF=0; static int nv; static vec arena; static vec *watch;
static signed char *val,*phase; static char *seen;
static int *level,*reason,*trail,*trail_lim; static int ntrail,nlim,qhead;
static double *act; static double inc=1.0;
static int *heap,*hpos,hn;
static inline int value(int l){ int v=val[l>>1]; return (l&1)?-v:v; }
static void hup(int i){ int v=heap[i]; while(i>0){int p=(i-1)/2; if(act[heap[p]]>=act[v])break; heap[i]=heap[p];hpos[heap[i]]=i;i=p;} heap[i]=v;hpos[v]=i;}
static void hdown(int i){ int v=heap[i]; for(;;){int c=2*i+1; if(c>=hn)break; if(c+1<hn&&act[heap[c+1]]>act[heap[c]])c++; if(act[heap[c]]<=act[v])break; heap[i]=heap[c];hpos[heap[i]]=i;i=c;} heap[i]=v;hpos[v]=i;}
static void hins(int v){ if(hpos[v]>=0)return; heap[hn]=v;hpos[v]=hn;hn++;hup(hn-1);}
static int hpop(void){ int v=heap[0]; hn--; hpos[v]=-1; if(hn>0){heap[0]=heap[hn];hpos[heap[0]]=0;hdown(0);} return v;}
static void bump(int v){ act[v]+=inc; if(act[v]>1e100){ for(int i=0;i<nv;i++)act[i]*=1e-100; inc*=1e-100;} if(hpos[v]>=0)hup(hpos[v]);}
static void enqueue(int l,int r){ int v=l>>1; val[v]=(l&1)?-1:1; level[v]=nlim; reason[v]=r; trail[ntrail++]=l;}
static int propagate(void){
  while(qhead<ntrail){ int p=trail[qhead++]; int fl=p^1; vec*ws=&watch[fl]; int i=0,j=0;
    while(i<ws->n){ int c=ws->a[i++]; int*L=arena.a+c+1; int sz=arena.a[c];
      if(L[0]==fl){L[0]=L[1];L[1]=fl;}
      if(value(L[0])==1){ws->a[j++]=c;continue;}
      int k; for(k=2;k<sz;k++) if(value(L[k])!=-1){ L[1]=L[k];L[k]=fl; push(&watch[L[1]],c); break;}
      if(k<sz) continue;
      ws->a[j++]=c;
      if(value(L[0])==-1){ while(i<ws->n) ws->a[j++]=ws->a[i++]; ws->n=j; qhead=ntrail; return c;}
      enqueue(L[0],c);
    }
    ws->n=j;
  }
  return -1;
}
static void cancel(int lv){ if(nlim<=lv)return; for(int i=ntrail-1;i>=trail_lim[lv];i--){int v=trail[i]>>1; phase[v]=val[v]; val[v]=0; hins(v);} ntrail=trail_lim[lv]; qhead=ntrail; nlim=lv;}
static int addclause(int*l,int n){ int c=arena.n; push(&arena,n); for(int i=0;i<n;i++)push(&arena,l[i]); push(&watch[l[0]],c); push(&watch[l[1]],c); return c;}
static int luby(int i){ int k; for(k=1;(1<<k)-1<i+1;k++); while((1<<k)-1!=i+1){ i-=(1<<(k-1))-1; for(k=1;(1<<k)-1<i+1;k++);} return 1<<(k-1);}

// ---- generator for the quadric-pair system ----
// spec file: n ; k forms (index or -1 for "no form") for 6 quadrics ; number of T monomials ; masks
static int gnv; static vec *G;
static void gemit(int*l,int k,int par){ if(k==0){ if(par){ push(G,0);} return; }
  for(int s=0;s<(1<<k);s++){ if((__builtin_popcount(s)&1)!=par){ for(int i=0;i<k;i++) push(G,((s>>i)&1)?-l[i]:l[i]); push(G,0);} } }
static void gxor(int*l,int k,int par){ int buf[4]; int *cur=(int*)malloc(sizeof(int)*(k+1)); memcpy(cur,l,sizeof(int)*k); int st=0;
  while(k-st>4){ int t=++gnv; buf[0]=cur[st];buf[1]=cur[st+1];buf[2]=cur[st+2];buf[3]=t; gemit(buf,4,0); st+=2; cur[st]=t; }
  gemit(cur+st,k-st,par); free(cur); }
static void genquad_arr(int n,int*forms,int nt,int*T,vec*gen);
static void genquad(const char*fn,vec*gen){ FILE*f=fopen(fn,"r"); int n,forms[6],nt; if(fscanf(f,"%d",&n)!=1)exit(1);
  for(int i=0;i<6;i++) if(fscanf(f,"%d",&forms[i])!=1)exit(1);
  if(fscanf(f,"%d",&nt)!=1)exit(1); int *T=(int*)malloc(sizeof(int)*(nt+1)); for(int i=0;i<nt;i++) if(fscanf(f,"%d",&T[i])!=1)exit(1); fclose(f);
  genquad_arr(n,forms,nt,T,gen); }
static void genquad_arr(int n,int*forms,int nt,int*T,vec*gen){
  int nq=n*(n-1)/2; int *quad=(int*)malloc(sizeof(int)*nq); int q=0; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)quad[q++]=(1<<i)|(1<<j);
  G=gen; gnv=6*nq; int NM=1<<n;
  // (L): per cubic monomial list of vars
  vec *lst=(vec*)calloc(NM,sizeof(vec)); char *inT=(char*)calloc(NM,1); for(int i=0;i<nt;i++)inT[T[i]]=1;
  for(int i=0;i<6;i++){ if(forms[i]==-2){ for(int k=0;k<nq;k++){ push(G,-(nq*i+k+1)); push(G,0);} } if(forms[i]<0)continue; int fb=1<<forms[i]; for(int k=0;k<nq;k++) if(!(quad[k]&fb)) push(&lst[quad[k]|fb],nq*i+k+1); }
  for(int m=0;m<NM;m++){ if(__builtin_popcount(m)!=3)continue; if(lst[m].n==0&&!inT[m])continue; gxor(lst[m].a,lst[m].n,inT[m]); lst[m].n=0; }
  // (S)
  for(int i=0;i<3;i++) for(int k=0;k<nq;k++) for(int k2=0;k2<nq;k2++){ if(quad[k]&quad[k2])continue; int a=nq*(2*i)+k+1,b=nq*(2*i+1)+k2+1; int t=++gnv;
      push(G,-t);push(G,a);push(G,0); push(G,-t);push(G,b);push(G,0); push(G,t);push(G,-a);push(G,-b);push(G,0); push(&lst[quad[k]|quad[k2]],t); }
  for(int m=0;m<NM;m++){ if(__builtin_popcount(m)!=4)continue; if(lst[m].n) gxor(lst[m].a,lst[m].n,0); }
  nv=gnv; }
int main(int argc,char**argv){
  double tl=1e18; vec gen={0,0,0};
  if(strcmp(argv[1],"-b")==0){ tl=argc>3?atof(argv[3]):1e18; FILE*f=fopen(argv[2],"r"); vec all={0,0,0}; int xx; while(fscanf(f,"%d",&xx)==1) push(&all,xx); fclose(f);
    int pos=0; int N=all.a[pos++]; int child=0;
    for(int it=0;it<N;it++){ int n=all.a[pos++]; int forms[6]; for(int i=0;i<6;i++) forms[i]=all.a[pos++]; int nt=all.a[pos++]; int*T=all.a+pos; pos+=nt;
      fflush(stdout); pid_t p=fork(); if(p==0){ genquad_arr(n,forms,nt,T,&gen); child=1; break; } else { int stt; waitpid(p,&stt,0); } }
    if(!child) return 0; }
  else if(strcmp(argv[1],"-q")==0){ tl=argc>3?atof(argv[3]):1e18; genquad(argv[2],&gen); }
  else { FILE*f=fopen(argv[1],"r"); tl=argc>2?atof(argv[2]):1e18; int nc; char buf[256];
    for(;;){ int ch=fgetc(f); if(ch=='c'){if(!fgets(buf,256,f))break;continue;} if(ch=='p'){if(fscanf(f," cnf %d %d",&nv,&nc)!=2)return 1;break;} }
    int x; while(fscanf(f,"%d",&x)==1) push(&gen,x); fclose(f); }
  watch=(vec*)calloc(2*nv,sizeof(vec)); val=(signed char*)calloc(nv,1); phase=(signed char*)malloc(nv); memset(phase,-1,nv); seen=(char*)calloc(nv,1);
  level=(int*)calloc(nv,sizeof(int)); reason=(int*)calloc(nv,sizeof(int)); trail=(int*)calloc(nv+1,sizeof(int)); trail_lim=(int*)calloc(nv+1,sizeof(int));
  act=(double*)calloc(nv,sizeof(double)); heap=(int*)calloc(nv,sizeof(int)); hpos=(int*)malloc(nv*sizeof(int)); for(int i=0;i<nv;i++){hpos[i]=-1;} for(int i=0;i<nv;i++)hins(i);
  vec cl={0,0,0}; int unsat=0;
  for(int gi=0;gi<gen.n;gi++){ int x=gen.a[gi]; if(x!=0){ int v=abs(x)-1; push(&cl,2*v+(x<0)); continue;}
    int n=0,taut=0; for(int i=0;i<cl.n;i++){ int d=0; for(int j=0;j<n;j++){ if(cl.a[j]==cl.a[i])d=1; if(cl.a[j]==(cl.a[i]^1))taut=1;} if(!d)cl.a[n++]=cl.a[i]; }
    if(!taut){ if(n==0)unsat=1; else if(n==1){ int vv=value(cl.a[0]); if(vv==-1)unsat=1; else if(vv==0)enqueue(cl.a[0],-1);} else addclause(cl.a,n); }
    cl.n=0; }
  if(getenv("PROOF")) PF=fopen(getenv("PROOF"),"w");
  clock_t t0=clock(); long conflicts=0; int restart=0; long budget=100*luby(0),cc=0;
  if(!unsat && propagate()>=0) unsat=1;
  vec out={0,0,0};
  while(!unsat){
    int confl=propagate();
    if(confl>=0){ conflicts++; cc++;
      if(nlim==0){unsat=1;break;}
      out.n=0; push(&out,0); int pathC=0,p=-1,idx=ntrail-1;
      do{ int*L=arena.a+confl+1; int sz=arena.a[confl];
        for(int k=(p==-1?0:1);k<sz;k++){ int q=L[k],v=q>>1; if(!seen[v]&&level[v]>0){ bump(v); seen[v]=1; if(level[v]>=nlim)pathC++; else push(&out,q);} }
        while(!seen[trail[idx--]>>1]); p=trail[idx+1]; confl=reason[p>>1]; seen[p>>1]=0; pathC--;
      }while(pathC>0);
      out.a[0]=p^1; int bl=0,bi=1;
      for(int i=1;i<out.n;i++){ int lv=level[out.a[i]>>1]; if(lv>bl){bl=lv;bi=i;} seen[out.a[i]>>1]=0; }
      if(out.n>1){int t=out.a[1];out.a[1]=out.a[bi];out.a[bi]=t;}
      if(PF){ for(int i=0;i<out.n;i++){ int q=out.a[i]; fprintf(PF,"%d ",(q&1)?-((q>>1)+1):((q>>1)+1)); } fprintf(PF,"0\n"); }
      cancel(bl);
      if(out.n==1) enqueue(out.a[0],-1); else { int c=addclause(out.a,out.n); enqueue(out.a[0],c); }
      inc/=0.95;
      if((conflicts&1023)==0 && (double)(clock()-t0)/CLOCKS_PER_SEC>tl){ printf("s UNKNOWN\nc conflicts %ld\n",conflicts); return 0; }
    } else {
      if(cc>=budget){ cc=0; restart++; budget=100*luby(restart); cancel(0); continue; }
      int v=-1; while(hn>0){ int u=hpop(); if(val[u]==0){v=u;break;} }
      if(v<0){ printf("s SATISFIABLE\nv "); for(int i=0;i<nv;i++)putchar(val[i]>0?'1':'0'); printf("\nc conflicts %ld\n",conflicts); return 0; }
      trail_lim[nlim++]=ntrail; enqueue(2*v+(phase[v]<0),-1);
    }
  }
  if(PF){ fprintf(PF,"0\n"); fclose(PF);}
  printf("s UNSATISFIABLE\nc conflicts %ld time %.1f\n",conflicts,(double)(clock()-t0)/CLOCKS_PER_SEC); return 0;
}
