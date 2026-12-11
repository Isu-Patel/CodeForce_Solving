n = int(input())

MOD = 1000003

if n == 0:
    print(1)
else:
    print(pow(3, n - 1, MOD))