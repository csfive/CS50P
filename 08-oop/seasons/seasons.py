import sys
from datetime import date

import inflect


def main():
    try:
        birth_date = date.fromisoformat(input("Date of Birth: ").strip())
    except ValueError:
        sys.exit("Invalid date")

    minutes = calculate_minutes(birth_date, date.today())
    print(format_minutes(minutes))


def calculate_minutes(birth_date, today):
    return (today - birth_date).days * 24 * 60


def format_minutes(minutes):
    engine = inflect.engine()
    words = engine.number_to_words(minutes, andword="").capitalize()
    return f"{words} {engine.plural('minute', minutes)}"


if __name__ == "__main__":
    main()
