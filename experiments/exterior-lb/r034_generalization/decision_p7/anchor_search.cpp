// Enumerate oriented incidences. Only positive assignments are used as seeds.
#include <array>
#include <iostream>
#include <algorithm>
#include <cstdlib>
using namespace std;
struct Slot {int c, a, b, u, v;};
array<Slot,7> slots;
int owner[21], firstrow[7][3], secondrow[7][3], assigned[7];
long long leaves=0;
int mask, slope;
bool finish(){
    ++leaves;
    int need[7]; fill(need,need+7,-1);
    for(int i=0;i<7;i++) if(assigned[i]){
        Slot t=slots[i];
        int j=owner[t.v];
        bool covered=false;
        for(int k=0;k<7;k++) if(assigned[k] && k!=i){
            Slot r=slots[k];
            if(r.b==t.v && r.v==t.b) covered=true;
            if(k==j && r.u==t.b) covered=true;
        }
        if(covered) continue;
        if(assigned[j] || (need[j]>=0 && need[j]!=t.b)) return false;
        need[j]=t.b;
    }
    for(int i=0;i<7;i++) if(!assigned[i]){
        slots[i]={firstrow[i][0],firstrow[i][1],firstrow[i][2],
                  need[i]>=0 ? need[i]:firstrow[(i+1)%7][0],-1};
    }
    return true;
}
bool search(int row){
    if(row==7) return finish();
    if(!(mask>>row&1)) return search(row+1);
    for(int p=0;p<3;p++){
        int c=secondrow[row][p], i=owner[c];
        if(assigned[i]) continue;
        assigned[i]=1;
        int pos=find(firstrow[i],firstrow[i]+3,c)-firstrow[i];
        for(int a=1;a<=2;a++) for(int u=1;u<=2;u++){
            slots[i]={c,firstrow[i][(pos+a)%3],firstrow[i][(pos+3-a)%3],
                      secondrow[row][(p+u)%3],secondrow[row][(p+3-u)%3]};
            if(search(row+1)) return true;
        }
        assigned[i]=0;
    }
    return false;
}
int main(int argc,char**argv){
    if(argc!=3) return 1;
    slope=atoi(argv[1]); mask=atoi(argv[2]);
    if((slope!=2 && slope!=3) || mask<1 || mask>127) return 2;
    for(int b=0;b<7;b++){
        firstrow[b][0]=b;firstrow[b][1]=7+b;firstrow[b][2]=14+slope*b%7;
        secondrow[b][0]=b;secondrow[b][1]=7+(b+1)%7;secondrow[b][2]=14+(slope*b+1)%7;
        for(int v:firstrow[b]) owner[v]=b;
    }
    bool found=search(0);
    cout<<slope<<" "<<mask<<" "<<leaves<<" "<<found<<"\n";
    if(found) for(auto s:slots) cout<<s.c<<" "<<s.a<<" "<<s.b<<" "<<s.u<<" "<<s.v<<"\n";
}
