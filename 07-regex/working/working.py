import re


def main():
    print(convert(input("Hours: ")))


def convert(s):
    match = re.fullmatch(
        r"(\d{1,2})(?::(\d{2}))? (AM|PM) to (\d{1,2})(?::(\d{2}))? (AM|PM)",
        s,
    )
    if not match:
        raise ValueError("Invalid format")

    sh, sm, sp, eh, em, ep = match.groups()
    start = to_24_hour(int(sh), int(sm or 0), sp)
    end = to_24_hour(int(eh), int(em or 0), ep)
    return f"{start} to {end}"


def to_24_hour(hour, minute, period):
    if not (1 <= hour <= 12) or not (0 <= minute <= 59):
        raise ValueError("Time out of range")
    if period == "AM":
        hour = 0 if hour == 12 else hour
    elif hour != 12:
        hour += 12
    return f"{hour:02}:{minute:02}"


if __name__ == "__main__":
    main()
