import math 
A, B = map(int, input().split())
sub = float(A / B)
print(sub)
print("floor", A, "/", B, "=", math.floor(sub))
print("ceil", A, "/", B, "=", math.ceil(sub))
print("round", A, "/", B, "=", round(sub))