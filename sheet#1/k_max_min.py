A, B, C = map(int, input().split())
if A <= B and A <= C:
    min = A
elif B <= C:
    min = B
else:
    min = C
if A >= B and A >= C:
    max = A
elif B >= C:
    max = B
else:
    max = C
print(min, max)