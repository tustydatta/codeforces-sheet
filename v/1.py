t = int(input())
i = 1
print(t)
while i<=t:
    count = 0
    n = int(input())
    j = 1
    print(n)
    while j<=n:
        b = int(input())
        print(b)
        if b<j:
            count += 1
            print(count)
        j += 1
        print(count)
    print(count)
    i += 1