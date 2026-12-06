import random


def main():
    level = get_level()
    score = 0

    for _ in range(10):
        x = generate_integer(level)
        y = generate_integer(level)
        if solve_problem(x, y):
            score += 1

    print(f"Score: {score}")


def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if level in [1, 2, 3]:
                return level
        except ValueError:
            pass


def generate_integer(level):
    if level == 1:
        return random.randint(0, 9)
    if level in [2, 3]:
        return random.randint(10 ** (level - 1), 10**level - 1)
    raise ValueError


def solve_problem(x, y):
    for _ in range(3):
        try:
            answer = int(input(f"{x} + {y} = "))
            if answer == x + y:
                return True
        except ValueError:
            pass
        print("EEE")

    print(f"{x} + {y} = {x + y}")
    return False


if __name__ == "__main__":
    main()
