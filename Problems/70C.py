import sys
from math import gcd

input = sys.stdin.readline

maxx, maxy, w = map(int, input().split())

groups_y = {}

for b in range(1, maxy + 1):
    rb = int(str(b)[::-1])
    g = gcd(b, rb)

    key = (b // g, rb // g)
    groups_y.setdefault(key, []).append(b)

tree = [0] * (maxy + 1)

def add(i):
    while i <= maxy:
        tree[i] += 1
        i += i & -i

def kth(k):
    pos = 0
    step = 1 << (maxy.bit_length() - 1)

    while step:
        nxt = pos + step

        if nxt <= maxy and tree[nxt] < k:
            pos = nxt
            k -= tree[nxt]

        step >>= 1

    return pos + 1

total = 0
best = float('inf')

for a in range(1, maxx + 1):
    ra = int(str(a)[::-1])
    g = gcd(a, ra)

    p = a // g
    q = ra // g

    matching = groups_y.get((q, p), [])

    for b in matching:
        add(b)

    total += len(matching)

    if total >= w:
        y = kth(w)
        best = min(best, a * y)

        if a >= best:
            break

if best == float('inf'):
    print(-1)
else:
    print(best // 1 if best == int(best) else best)