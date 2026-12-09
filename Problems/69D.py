import sys
from functools import lru_cache

input = sys.stdin.readline

x, y, n, d = map(int, input().split())

vectors = [
    tuple(map(int, input().split()))
    for _ in range(n)
]

limit = d * d

@lru_cache(maxsize=None)

def win(x, y, turn, mask):

    for a, b in vectors:
        nx = x + a
        ny = y + b

        if nx * nx + ny * ny <= limit:
            if not win(nx, ny, 1 - turn, mask):
                return True

    bit = 1 << turn

    if not (mask & bit):
        if not win(y, x, 1 - turn, mask | bit):
            return True

    return False

if win(x, y, 0, 0):
    print("Anton")
else:
    print("Dasha")