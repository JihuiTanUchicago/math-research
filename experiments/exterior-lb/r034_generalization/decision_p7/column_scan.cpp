// Enumerate both ten-bit mixed columns in Gray order, retaining the full affine kernel.
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>
using Word = uint32_t;
using Basis = std::array<Word,32>;

bool insert(Basis &basis, Word v) {
    while(v) {
        unsigned p=31-__builtin_clz(v);
        if(!basis[p]) { basis[p]=v; return true; }
        v ^= basis[p];
    }
    return false;
}
int main() {
    unsigned m,k;
    if(!(std::cin>>m>>k) || m>14) return 1;
    Basis constant{};
    Word v;
    for(unsigned i=0;i<10;++i) { std::cin>>v; insert(constant,v); }
    std::vector<Word> state(k+7);
    for(unsigned b=0;b<7;++b) std::cin>>state[k+b];
    std::array<std::vector<Word>,20> delta;
    for(unsigned j=0;j<k+7;++j)
        for(auto &col:delta) { std::cin>>v; col.push_back(v); }
    if(!std::cin) return 1;
    for(unsigned t=0;t<(1u<<20);++t) {
        if(t) {
            const auto &change=delta[__builtin_ctz(t)];
            for(unsigned j=0;j<state.size();++j) state[j]^=change[j];
        }
        Basis active=constant;
        for(unsigned j=0;j<k;++j) insert(active,state[j]);
        bool ok=true;
        for(unsigned j=k;j<k+7 && ok;++j) ok=!insert(active,state[j]);
        if(ok) std::cout<<(t^(t>>1))<<'\n';
    }
}
