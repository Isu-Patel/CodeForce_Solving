import sys
import heapq

input = sys.stdin.readline

n, k = map(int, input().split())
a = [int(input()) for _ in range(n)]

freq = {}
heap = []

for i in range(k):
    x = a[i]
    freq[x] = freq.get(x, 0) + 1

for x, count in freq.items():
    if count == 1:
        heapq.heappush(heap, -x)

answers = []

def get_answer():
    while heap and freq.get(-heap[0], 0) != 1:
        heapq.heappop(heap)

    if heap:
        return str(-heap[0])
    return "Nothing"

answers.append(get_answer())

for i in range(k, n):

    old = a[i - k]
    freq[old] -= 1

    if freq[old] == 1:
        heapq.heappush(heap, -old)


    new = a[i]
    freq[new] = freq.get(new, 0) + 1

    if freq[new] == 1:
        heapq.heappush(heap, -new)

    answers.append(get_answer())

print("\n".join(answers))
