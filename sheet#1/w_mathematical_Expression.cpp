#include <iostream>
#include <bits/stdc++.h>
using namespace std;
int main() {
    int A, B, C;
    char S, Q;
    char a='+', b='-', c='*';
    cin>>A>>S>>B>>Q>>C;
    if(S == a){
        if(A+B == C) cout<<"Yes";
        else cout<<A+B;
    }
    else if(S == b){
        if(A-B == C) cout<<"Yes";
        else cout<<A-B;
    }
    else if(S == c){
        if(A*B == C) cout<<"Yes";
        else cout<<A*B;
    }
    return 0;
}