import sys
from array import array
from bisect import bisect_left

data = sys.stdin.buffer.read()

def get_ints(data):
    num = 0
    reading = False

    for c in data:
        if 48 <= c <= 57:
            num = num * 10 + c - 48
            reading = True

        elif reading:
            yield num
            num = 0
            reading = False

    if reading:
        yield num

it = get_ints(data)

n = next(it)

entry = array('i', (next(it) for _ in range(n)))

exit_pos = array('i', [0]) * (n + 1)

for pos in range(1, n + 1):
    ray = next(it)
    exit_pos[ray] = pos

tails = array('i')

for ray in entry:
    val = -exit_pos[ray]

    j = bisect_left(tails, val)

    if j == len(tails):
        tails.append(val)
    else:
        tails[j] = val

print(len(tails))
