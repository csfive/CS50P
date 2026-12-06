def main():
    time = convert(input("What time is it? "))
    if 7.0 <= time <= 8.0:
        print("breakfast time")
    elif 12.0 <= time <= 13.0:
        print("lunch time")
    elif 18.0 <= time <= 19.0:
        print("dinner time")


def convert(time):
    time = time.strip().lower()
    if time.endswith(" a.m."):
        hours_str, minutes_str = time.removesuffix(" a.m.").split(":")
        hours = int(hours_str) % 12
    elif time.endswith(" p.m."):
        hours_str, minutes_str = time.removesuffix(" p.m.").split(":")
        hours = int(hours_str) % 12 + 12
    else:
        hours_str, minutes_str = time.split(":")
        hours = int(hours_str)
    return hours + int(minutes_str) / 60


if __name__ == "__main__":
    main()
