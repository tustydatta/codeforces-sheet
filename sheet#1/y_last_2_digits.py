A, B, C, D = map(int, input().split())
mul = A*B*C*D
x = mul % 100
print(f"{x:02d}")