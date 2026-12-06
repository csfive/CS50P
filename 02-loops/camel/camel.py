camel = input("camelCase: ").strip()
print("snake_case: ", end="")

for ch in camel:
    if ch.isupper():
        print(f"_{ch.lower()}", end="")
    else:
        print(ch, end="")

print()
