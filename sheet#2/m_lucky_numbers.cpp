#include<iostream>
using namespace std;
int luckycheck(int x){
    int count=0, ram=x;
    while(x!=0)
    {
        int s=x%10;
        if(s!=4 && s!=7){
            count++;
            break;
        }
        x=x/10;
    }
    if(count==0)  return ram;
    else return -1;
}
int main()
{
    int a, b;
    cin>>a>>b;
    int r = luckycheck(a);
    int t = luckycheck(b);
    if(r==-1&&t==-1)cout<<-1;
    else if(r==-1)cout<<7<<" "<<t;
    else if(t==-1)cout<<r<<" "<<7;
    else cout<<r<<" "<<t;
}


