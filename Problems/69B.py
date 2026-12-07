n, m = map(int, input().split())

athletes = []

for i in range(m):
    l, r, t, c = map(int, input().split())
    athletes.append((l, r, t, c, i))

ans = 0

for section in range(1, n + 1):
    best = None

    for l, r, t, c, i in athletes:
        if l <= section <= r:
            if best is None or (t, i) < (best[2], best[4]):
                best = (l, r, t, c, i)

    if best is not None:
        ans += best[3]

print(ans)