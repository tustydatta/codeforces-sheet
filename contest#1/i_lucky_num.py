N = int(input())
f = N//10
l = N%10
if l == 0:
    print("YES")
elif f%l == 0 or l%f == 0:
    print("YES")
else:
    print("NO")