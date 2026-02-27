#include<iostream>
using namespace std;
int main()
{
    int t;cin>>t;
    long long a[15];
    for(int x=0; x<t; x++)
    {
        cin>>a[x];
    }
    for(int x=0; x<t; x++)
    {
        long long fact=1;
        for(int i=1; i<=a[x]; i++)
        {
            fact*=i;
        }
        cout<<fact;
        if(x<t-1)cout<<endl;
    }
}
