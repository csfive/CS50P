while True:
    try:
        x_str, y_str = input("Fraction: ").strip().split("/")
        x = int(x_str)
        y = int(y_str)
        fraction = x / y
        if 0 <= x <= y:
            break
    except (ValueError, ZeroDivisionError):
        pass

percentage = round(fraction * 100)
if percentage <= 1:
    print("E")
elif percentage >= 99:
    print("F")
else:
    print(f"{percentage}%")
