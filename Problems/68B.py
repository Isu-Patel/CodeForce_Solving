import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, k = data[0], data[1]
    energy = data[2:2 + n]
    efficiency = (100 - k) / 100

    low, high = 0.0, float(max(energy))
    for _ in range(100):
        target = (low + high) / 2
        available = sum(max(amount - target, 0) for amount in energy) * efficiency
        required = sum(max(target - amount, 0) for amount in energy)
        if available >= required:
            low = target
        else:
            high = target

    print(f"{low:.10f}")


if __name__ == "__main__":
    main()