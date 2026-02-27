def swap(x, y):
    return y, x
l, r = map(int, input().split())
if l>r:
    l, r = swap(l, r)
count = 0
for i in range(l, r):
    count += 1
if count == 1 or count==0:
    print("YES")
else:
    print("NO")