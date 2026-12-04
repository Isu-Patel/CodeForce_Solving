import sys
from itertools import product


def pipe_cost(amount, activation):
    return activation + amount * amount if amount else 0


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return

    n = data[0]
    edges = [[None] * n for _ in range(n)]
    pos = 1
    for _ in range(n * (n - 1) // 2):
        source, target, low, high, activation = data[pos:pos + 5]
        pos += 5
        edges[source - 1][target - 1] = (low, high, activation)

    first_ranges = [
        range(edges[0][target][0], edges[0][target][1] + 1)
        for target in range(1, n)
    ]
    dp = {}
    for amounts in product(*first_ranges):
        cost = sum(
            pipe_cost(amount, edges[0][target][2])
            for target, amount in enumerate(amounts, start=1)
        )
        dp[amounts] = max(dp.get(amounts, -1), cost)

    for node in range(1, n - 1):
        outgoing_ranges = [
            range(edges[node][target][0], edges[node][target][1] + 1)
            for target in range(node + 1, n)
        ]
        choices_by_sum = {}
        for amounts in product(*outgoing_ranges):
            total = sum(amounts)
            cost = sum(
                pipe_cost(amount, edges[node][target][2])
                for target, amount in zip(range(node + 1, n), amounts)
            )
            choices_by_sum.setdefault(total, []).append((amounts, cost))

        next_dp = {}
        for pending, accumulated_cost in dp.items():
            for amounts, added_cost in choices_by_sum.get(pending[0], ()):
                next_pending = tuple(
                    pending[index + 1] + amounts[index]
                    for index in range(len(amounts))
                )
                total_cost = accumulated_cost + added_cost
                if total_cost > next_dp.get(next_pending, -1):
                    next_dp[next_pending] = total_cost
        dp = next_dp

    if not dp:
        print("-1 -1")
        return

    minimum_flow = min(pending[0] for pending in dp)
    maximum_cost = max(
        cost for pending, cost in dp.items() if pending[0] == minimum_flow
    )
    print(minimum_flow, maximum_cost)


if __name__ == "__main__":
    main()