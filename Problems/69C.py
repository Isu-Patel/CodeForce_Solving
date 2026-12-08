k, n, m, q = map(int, input().split())

basic = []
for _ in range(n):
    basic.append(input().strip())

recipes = []

for _ in range(m):
    line = input().strip()
    name, components = line.split(": ")

    required = {}
    for item in components.split(", "):
        artifact, count = item.split()
        required[artifact] = int(count)

    recipes.append((name, required))

inventory = [{} for _ in range(k + 1)]

for _ in range(q):
    friend, artifact = input().split()
    friend = int(friend)

    inv = inventory[friend]

    inv[artifact] = inv.get(artifact, 0) + 1

    for name, required in recipes:
        possible = True

        for component, count in required.items():
            if inv.get(component, 0) < count:
                possible = False
                break

        if possible:
            for component, count in required.items():
                inv[component] -= count
            
            inv[name] = inv.get(name, 0) + 1
            break

for friend in range(1, k + 1):
    inv = inventory[friend]

    result = [(name, count) for name, count in inv.items() if count > 0]
    result.sort()

    print(len(result))

    for name, count in result:
        print(name, count)
