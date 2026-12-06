def main():
    print(f"${value(input('Greeting: '))}")


def value(greeting):
    normalized = greeting.strip().lower()
    if normalized.startswith("hello"):
        return 0
    if normalized.startswith("h"):
        return 20
    return 100


if __name__ == "__main__":
    main()
