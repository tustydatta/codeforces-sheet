n, k, a = map(int, input().split())
x = (n*k)//a
print(type(x))
# if x>2147483647:
#     print("long long")
# elif x<=2147483647:
#     print("int")
# elif type(x) == float:
#     print("double")