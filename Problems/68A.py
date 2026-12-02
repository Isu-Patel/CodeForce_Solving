p1, p2, p3, p4, a, b = map(int, input().split())
limit = min(p1, p2, p3, p4)
print(max(0, min(b, limit - 1) - a + 1))