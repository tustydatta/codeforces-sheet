N = float(input())
x = N - int(N)
if x == 0:
    print("int", int(N))
else:
    print("float", int(N), round(x,3))