// Worst uniform-arrival waits for repeating services. Exact, small registered grids.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <string>
using namespace std;
using Vec=array<int,4>;
using I=long long;

template<class T> string packed(const T &v,int k){
    string s;
    for(int i=0;i<k;i++) s+=(i?" ":"")+to_string(v.at(i));
    return s;
}

struct Job{
    int k,L;
    Vec n,h{},r{},phase{},witness{};
    I best=0,aligned=0,states=0,ties=0;
    int events[80]{};

    I energy(){
        int size=0;
        for(int i=0;i<k;i++){
            for(int j=phase.at(i);j<L;j+=h[i]) events[size++]=j;
        }
        sort(events,events+size);
        I value=0;
        for(int j=0;j<size;j++){
            int d=(j+1<size?events[j+1]:L+events[0])-events[j];
            value+=I(d)*d;
        }
        return value;
    }

    void enumerate(int i){
        if(i==k){
            I s=energy();
            if(!states) aligned=s;
            if(s>best){best=s;witness=phase;ties=0;}
            ties+=s==best;
            states++;
            return;
        }
        for(phase.at(i)=0;phase.at(i)<r.at(i);phase.at(i)++)enumerate(i+1);
    }

    void run(){
        L=1;
        for(int i=0;i<k;i++)L=lcm(L,n[i]);
        I product=1;
        int orbit=1;
        for(int i=0;i<k;i++){
            h[i]=L/n[i];
            r.at(i)=gcd(h[i],orbit);
            orbit=lcm(h[i],orbit);
            product*=h[i];
        }
        enumerate(0);
        assert(states*orbit==product);
        phase=witness;
        assert(best==energy());
        cout<<packed(n,k)<<','<<L<<','<<packed(h,k)<<','<<states<<','<<ties<<','<<aligned<<','<<best<<','<<packed(witness,k)<<'\n';
    }
};

void generate(Vec v,int k,int i,int lo,int hi){
    if(i==k){Job{k,0,v}.run();return;}
    for(int b=lo;b<=hi;b++){
        v.at(i)=b;
        generate(v,k,i+1,b,hi);
    }
}
int main(){
    cout<<"counts,ticks,periods,states,ntied,aligned,worst,phase\n";
    for(int k=2;k<=4;k++) generate({},k,0,2,k==4?10:20);
}
