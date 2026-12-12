n = int(input())
text = input().strip()

sentences = []
start = 0

for i, ch in enumerate(text):
    if ch in ".?!":
        sentences.append(text[start:i + 1])
        start = i + 2

messages = 1
current_length = 0

for sentence in sentences:
    length = len(sentence)

    if length > n:
        print("Impossible")
        break

    if current_length == 0:
        current_length = length
    elif current_length + 1 + length <= n:
        current_length += 1 + length
    else:
        messages += 1
        current_length = length

else:
    print(messages)
    