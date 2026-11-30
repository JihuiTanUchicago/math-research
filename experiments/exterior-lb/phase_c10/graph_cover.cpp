#define main cover_main
#include "cover.cpp"
#undef main
struct Maybe{Eq e;bool ok=false;};
int main(){Data D(7);ifstream in("graph-input.txt");ofstream out("graph-survivors.txt"), detail("graph-a-survivors.txt");int lam,c,orbit,n,dim,h,w,k;long long records=0,cases=0,compatible=0,solutions=0,passed=0;map<pair<int,int>,int> survivors;while(in>>lam>>c>>orbit>>n>>dim){assert(n==7&&(dim==4||dim==3));vector<U>B(dim);array<U,3>T;for(auto&x:B)in>>x;for(auto&x:T)in>>x;in>>h>>w>>k;vector<int> ker(k);for(int&x:ker)in>>x;
 Lin L;for(U q:B)for(int i=0;i<7;i++)L.add(D.wedge(1<<i,q));for(U &t:T)t=L.red(t);
 array<array<Maybe,128>,3> all;
 for(int a=0;a<128;a++){vector<U> cols(D.m);Lin I;for(int j=0;j<D.m;j++){cols[j]=L.red(D.wedge(a,1ull<<j));I.add(cols[j]);}for(int i=0;i<3;i++){auto &v=all[i][a];if(I.red(T[i]))continue;v.ok=true;v.e.m=D.m;for(int r=0;r<D.k;r++){U row=(T[i]>>r&1)<<D.m;for(int j=0;j<D.m;j++)row|=(cols[j]>>r&1)<<j;assert(v.e.add(row));}}}
 int a=w;long long count=0;for(int j=0;j<(1<<k);j++){if(j)a^=ker[__builtin_ctz((unsigned)j)];cases++;auto &p=all[0][a&127],&q=all[1][(a>>7)&127],&r=all[2][(a>>14)&127];if(!p.ok||!q.ok||!r.ok)continue;compatible++;Eq f=p.e;if(!f.add(q.e)||!f.add(r.e))continue;solutions++;count++;detail<<lam<<' '<<c<<' '<<orbit<<' '<<n<<' '<<dim;for(U v:B)detail<<' '<<v;detail<<' '<<h<<' '<<a<<'\n';}
 records++;if(count){passed++;survivors[{lam,c}]=orbit;out<<lam<<' '<<c<<' '<<orbit<<' '<<n<<' '<<dim;for(U v:B)out<<' '<<v;out<<' '<<h<<' '<<count<<'\n';}}
 long long weighted=0;for(auto [p,w]:survivors)weighted+=w;cout<<"graph records "<<records<<" a triples "<<cases<<" individual compatible "<<compatible<<" common "<<solutions<<" remaining records "<<passed<<" orbits "<<survivors.size()<<" weighted cases "<<weighted<<'\n';}
