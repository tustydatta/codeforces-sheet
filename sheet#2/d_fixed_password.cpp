#include <iostream>
using namespace std;
int main()
{
    int right = 1999, pass;
    while(cin>>pass){
        if(pass == right){
            cout<<"Correct";
            break;
        }
        else
            cout<<"Wrong"<<endl;
    }
}
