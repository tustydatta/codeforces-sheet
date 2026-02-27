A, B, C, D = map(int, input().split())
x = int(pow(A, B))
y = int(pow(C, D))
if x > y:
    print("YES")
else:
    print("NO")


# #include <iostream>
# #include <cmath>
# using namespace std;
# int main() {
#     long long A,B,C,D,x,y;
#     cin>>A>>B>>C>>D;
#     x = pow(A,B);
#     y = pow(C,D);
#     if(x>y) cout<<"YES";
#     else cout<<"NO";
#     return 0;
# }