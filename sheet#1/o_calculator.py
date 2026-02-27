A, S, B = map(int, input().split())
print(A, S, B)

## c++
#include <iostream>
# using namespace std;
# int main() {
#     int A, B;
#     char S;
#     char a='+', b='-', c='*', d='/';
#     cin>>A>>S>>B;
#     if(S == a){
#         cout<<A+B;
#     }
#     else if(S == b){
#         cout<<A-B;
#     }
#     else if(S == c){
#         cout<<A*B;
#     }
#     else{
#         cout<<A/B;
#     }
#     return 0;
# }