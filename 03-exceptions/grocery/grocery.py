groceries = {}

while True:
    try:
        item = input().strip().upper()
    except EOFError:
        print()
        break

    groceries[item] = groceries.get(item, 0) + 1

for item in sorted(groceries):
    print(f"{groceries[item]} {item}")
