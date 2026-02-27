#include<iostream>
using namespace std;
int main()
{
    int x;cin>>x;
    int ram=x, tamp=0;
    while(x!=0){
        tamp=tamp*10+x%10;
        x=x/10;
    }
    cout<<tamp<<endl;
    if(ram==tamp)cout<<"YES";
    else cout<<"NO";
}

