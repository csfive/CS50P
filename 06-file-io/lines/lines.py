import sys

if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")
if len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")

path = sys.argv[1]
if not path.endswith(".py"):
    sys.exit("Not a Python file")

try:
    with open(path) as file:
        count = 0
        for line in file:
            stripped = line.lstrip()
            if stripped and not stripped.startswith("#"):
                count += 1
        print(count)
except FileNotFoundError:
    sys.exit("File does not exist")
