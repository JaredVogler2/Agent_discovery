// Independent labeled integer-orbit search. C++17.
#include <algorithm>
#include <array>
#include <iostream>
#include <numeric>
#include <vector>
#include <cassert>
using namespace std;
using I=long long;
int k;
array<int,4> n,h,shift0;
I best,aligned,visits;
int L;
I score(){
    I value=0; int total=0;
    // For coincident departures only the first line charges a gap.
    for(int i=0;i<k;i++){
        for(int t=shift0[i];t<L;t+=h[i]){
            int next=h[i];
            for(int j=0;j<k;j++)if(i!=j){
                int r=(shift0[j]-t)%h[j];
                if(r<0)r+=h[j];
                if(!r && j>i)r=h[j];
                next=min(next,r);
            }
            total+=next; value+=I(next)*next;
        }
    }
    assert(total==L); return value;
}
void phases(int i,int step){
    if(i==k){
        I p=score();
        if(!visits)aligned=p;
        best=max(p,best);
        visits++;
        return;
    }
    int m=gcd(step,h[i]);
    for(shift0[i]=0;shift0[i]<m;shift0[i]++)phases(i+1,lcm(step,h[i]));
}
void inputs(int i,int low){
    if(i<k){
        for(n[i]=low;n[i]<=(k==4?10:20);n[i]++)inputs(i+1,n[i]);
        return;
    }
    best=aligned=visits=0;
    L=1;
    for(int j=0;j<k;j++)L=lcm(L,n[j]);
    I size=1;
    int period=1;
    for(int j=0;j<k;j++){
        h[j]=L/n[j];
        period=lcm(period,h[j]);
        size*=h[j];
    }
    phases(0,1);
    assert(visits==size/period);
    for(int j=0;j<k;j++)cout<<n[j]<<' ';
    cout<<L<<' '<<aligned<<' '<<best<<' '<<visits<<'\n';
}
int main(){for(k=2;k<=4;k++)inputs(0,2);return 0;}

