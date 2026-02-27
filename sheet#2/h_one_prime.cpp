#include<iostream>
using namespace std;
int main()
{
    int x,count=0;cin>>x;
    if(x==1)
    {
        cout<<"NO";
        return 0;
    }
    for(int i=1; i<=x; i++){
        if(x%i==0){
            count++;
        }
    }
    if(count==2)cout<<"YES";
    else cout<<"NO";
}
