from flask import Flask
import calendar
from datetime import date, timedelta

application = Flask(__name__)


def nth_weekday(year, month, weekday, n):
    """Return the date of the nth weekday of a given month (weekday: Mon=0..Sun=6)."""
    first = date(year, month, 1)
    offset = (weekday - first.weekday()) % 7
    return first + timedelta(days=offset + 7 * (n - 1))


def last_weekday(year, month, weekday):
    """Return the date of the last given weekday of a month."""
    if month == 12:
        last = date(year, 12, 31)
    else:
        last = date(year, month + 1, 1) - timedelta(days=1)
    offset = (last.weekday() - weekday) % 7
    return last - timedelta(days=offset)


def federal_holidays_for(year):
    """Return a list of (date, name) tuples for US federal holidays in the given year."""
    return [
        (date(year, 1, 1), "New Year's Day"),
        (nth_weekday(year, 1, 0, 3), "Martin Luther King Jr. Day"),
        (nth_weekday(year, 2, 0, 3), "Washington's Birthday"),
        (last_weekday(year, 5, 0), "Memorial Day"),
        (date(year, 6, 19), "Juneteenth National Independence Day"),
        (date(year, 7, 4), "Independence Day"),
        (nth_weekday(year, 9, 0, 1), "Labor Day"),
        (nth_weekday(year, 10, 0, 2), "Columbus Day"),
        (date(year, 11, 11), "Veterans Day"),
        (nth_weekday(year, 11, 3, 4), "Thanksgiving Day"),
        (date(year, 12, 25), "Christmas Day"),
    ]


@application.route("/")
def days():
    days = list(calendar.day_name)
    return "<br>".join(days)


@application.route("/holidays")
def holidays_route():
    year = date.today().year
    lines = [f"US Federal Holidays for {year}:"]
    for holiday_date, name in federal_holidays_for(year):
        lines.append(f"{holiday_date.strftime('%A, %B %d, %Y')}: {name}")
    return "<br>".join(lines)


if __name__ == "__main__":
    year = date.today().year
    print(f"US Federal Holidays for {year}:")
    for holiday_date, name in federal_holidays_for(year):
        print(f"{holiday_date.strftime('%A, %B %d, %Y')}: {name}")
    application.run(debug=True)