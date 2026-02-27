#include<iostream>
using namespace std;
int main()
{
    int n; cin>>n;
    int a[n];
    for(int i = 0; i<n; i++)
    {
        cin>>a[i];
    }
    int a_max = 0;
    for(int j=0; j<n; j++)
    {
        if(a_max < a[j])
        {
            a_max = a[j];
        }
    }
    cout<<a_max;
}
