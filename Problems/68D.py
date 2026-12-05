import sys

input = sys.stdin.readline

h, q = map(int, input().split())

cost = {}

leaf_start = 1 << h

for _ in range(q):
    query = input().split()

    if query[0] == "add":
        v = int(query[1])
        e = int(query[2])

        while v:
            cost[v] = cost.get(v, 0) + e
            v //= 2

    else:
        v = 1
        probability = 1.0
        best = 0
        answer = 0.0

        while v < leaf_start:
            total = cost.get(v, 0)

            left = 2 * v
            right = left + 1

            left_cost = cost.get(left, 0)
            right_cost = cost.get(right, 0)

            left_component = total - left_cost
            right_component = total - right_cost

            if left_cost < left_component:
                answer += probability * 0.5 * max(
                    best, left_component
                )

                best = max(best, right_component)
                v = right
            else:
                answer += probability * 0.5 * max(
                    best, right_component
                )

                best = max(best, left_component)
                v = left

            probability *= 0.5

        answer += probability * max(best, cost.get(v, 0))

        print(f"{answer:.10f}")
