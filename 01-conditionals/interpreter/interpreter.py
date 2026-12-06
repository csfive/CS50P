x, y, z = input("Expression: ").strip().split()
left = float(x)
right = float(z)

match y:
    case "+":
        result = left + right
    case "-":
        result = left - right
    case "*":
        result = left * right
    case "/":
        result = left / right

print(f"{result:.1f}")
