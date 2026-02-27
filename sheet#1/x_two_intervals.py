L1, R1, L2, R2 = map(int, input().split())
if L1 <= L2 and L2 <= R1:
    if R1 <= R2:
        print(L2, R1)
    else:
        print(L2, R2)
elif L2 <= L1 and L1 <= R2:
    if R1 <= R2:
        print(L1, R1)
    else:
        print(L1, R2)
else:
    print(-1)