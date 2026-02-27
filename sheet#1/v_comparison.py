A, S, B = map()

# c++ code

# #include <iostream>
# using namespace std;
# int main() {
#     int A, B;
#     char S;
#     char a='<', b='>', c='=';
#     cin>>A>>S>>B;
#     if(S == a){
#         if(A < B) cout<<"Right";
#         else cout<<"Wrong";
#     }
#     else if(S == b){
#         if(A > B) cout<<"Right";
#         else cout<<"Wrong";
#     }
#     else if(S == c){
#         if(A == B) cout<<"Right";
#         else cout<<"Wrong";
#     }
#     return 0;
# }