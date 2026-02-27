n, m, k = map(int, input().split())
count = 0
if n == 0 or k == 0:
    print('0')
else:
    count = min(n, m, k)
    n -= count
    m -= count
    k -= count
    if n==0 or k==0:
        print(count)
    elif m==0:
        count += min(int(n//2), k)
        print(count)