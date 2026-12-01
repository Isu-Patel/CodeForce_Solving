import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]

points = [
    (data[i], data[i + 1])
    for i in range(1, 2 * n + 1, 2)
]

x1, y0 = points[0]
x2, _ = points[1]

left = min(x1, x2)
right = max(x1, x2)

for i in range(n):
    ux, uy = points[i]
    vx, vy = points[(i + 1) % n]

    dx = vx - ux
    dy = vy - uy
    c = dx * (y0 - uy) + dy * ux

    if dy > 0:
        left = max(left, -((-c) // dy))
    elif dy < 0:
        right = min(right, c // dy)
    elif c > 0:
        print(0)
        sys.exit()

print(max(0, right - left + 1))
