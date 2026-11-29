import sys
from array import array


def main():
    data = sys.stdin.buffer.read().split()
    insert_cost, delete_cost, replace_cost, exchange_cost = map(int, data[:4])
    source, target = data[4].decode(), data[5].decode()
    n, m = len(source), len(target)

    width = m + 2
    infinity = 10**9
    dp = array("i", [infinity]) * ((n + 2) * width)

    for i in range(n + 1):
        dp[(i + 1) * width + 1] = i * delete_cost
    for j in range(m + 1):
        dp[width + j + 1] = j * insert_cost

    last_source_row = [0] * 26

    for i in range(1, n + 1):
        last_matching_column = 0
        current_row = (i + 1) * width
        previous_row = i * width
        source_char = ord(source[i - 1]) - 97

        for j in range(1, m + 1):
            target_char = ord(target[j - 1]) - 97
            transposed_source_row = last_source_row[target_char]
            transposed_target_column = last_matching_column

            if source_char == target_char:
                substitution = 0
                last_matching_column = j
            else:
                substitution = replace_cost

            transposition = (
                dp[transposed_source_row * width + transposed_target_column]
                + (i - transposed_source_row - 1) * delete_cost
                + exchange_cost
                + (j - transposed_target_column - 1) * insert_cost
            )

            dp[current_row + j + 1] = min(
                dp[previous_row + j] + substitution,
                dp[current_row + j] + delete_cost,
                dp[previous_row + j + 1] + insert_cost,
                transposition,
            )

        last_source_row[source_char] = i

    print(dp[(n + 1) * width + m + 1])


if __name__ == "__main__":
    main()