X = ord(input())
if 48 <= X and X <= 57:
    print("IS DIGIT")
else:
    print("ALPHA")
    if 65 <= X and X <= 90:
        print("IS CAPITAL")
    else:
        print("IS SMALL")
