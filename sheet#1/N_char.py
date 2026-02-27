X = ord(input())
if 65 <= X and X <= 90:
    a = X - 65
    print(chr(97 + a))
else:
    a = X - 97
    print(chr(65 + a))