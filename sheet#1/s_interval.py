X = float(input())
if 0 <= X and X <= 25:
    print("Interval [0,25]")
elif 25 < X and X <= 50:
    print("Interval (25,50]")
elif 50 < X and X <= 75:
    print("Interval (50,75]")
elif 75 < X and X <= 100:
    print("Interval (75,100]")
else:
    print("Out of Intervals")