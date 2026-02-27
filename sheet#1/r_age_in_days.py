N = int(input())
print(int(N/365), "years")
y = N % 365
print(int(y/30), "months")
m = y % 30
print(int(m), "days")