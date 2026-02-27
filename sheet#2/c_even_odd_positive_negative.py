#include <iostream>
#include <string>
using namespace std;

int main() {
    int N, even=0, odd=0, positive=0, negative=0;
    cin>>N;
    int X[N];
    for(int i = 0; i < N; i++) {
        cin>>X[i];
        if(X[i]%2 ==0){
            even ++;
        }
        if(X[i]%2 !=0){
            odd ++;
        }
        if(X[i]>0){
            positive ++;
        }
        if(X[i]<0){
            negative ++;
        }
    }
    cout<<"Even: "<<even<<endl;
    cout<<"Odd: "<<odd<<endl;
    cout<<"Positive: "<<positive<<endl;
    cout<<"Negative: "<<negative<<endl;


    return 0;
}
