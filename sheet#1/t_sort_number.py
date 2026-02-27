def swap(x, y):
    return y, x
A, B, C = map(int, input().split())
x = A
y = B
z = C
if A > B:
    A, B = swap(A, B)
if A > C:
    A, C = swap(A, C)
if B > C:
    B, C = swap(B, C)
print(A)
print(B)
print(C)
print()
print(x)
print(y)
print(z)