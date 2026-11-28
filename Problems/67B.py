import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, k = data[0], data[1]
    b = data[2:]

    permutation = []
    for value in range(n, 0, -1):
        eligible_before = 0
        insert_at = 0

        for index, previous in enumerate(permutation):
            if previous >= value + k:
                eligible_before += 1
                insert_at = index + 1
                if eligible_before == b[value - 1]:
                    break

        if b[value - 1] == 0:
            insert_at = 0

        permutation.insert(insert_at, value)

    print(*permutation)


if __name__ == "__main__":
    main()