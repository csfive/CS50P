def main():
    print(f"Output: {shorten(input('Input: '))}")


def shorten(word):
    result = ""
    for ch in word:
        if ch.lower() not in "aeiou":
            result += ch
    return result


if __name__ == "__main__":
    main()
