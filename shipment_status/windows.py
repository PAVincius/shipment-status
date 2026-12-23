"""Delivery windows. See FEATURE_REQUEST.md."""
from datetime import date, timedelta

# Business days after the ship date: (earliest, latest).
TRANSIT_BUSINESS_DAYS = {
    "standard": (2, 4),
    "express": (1, 2),
}
SATURDAY = 5  # date.weekday() counts from Monday = 0


def add_business_days(start: date, days: int) -> date:
    """Return the date that is the given number of business days after start."""
    current = start
    while days > 0:
        current += timedelta(days=1)
        if current.weekday() < SATURDAY:
            days -= 1
    return current


def delivery_window(ship_date: date, service_level: str) -> tuple[date, date]:
    """Return the earliest and latest delivery dates."""
    if service_level not in TRANSIT_BUSINESS_DAYS:
        raise ValueError(f"unknown service level: {service_level!r}")
    earliest, latest = TRANSIT_BUSINESS_DAYS[service_level]
    return add_business_days(ship_date, earliest), add_business_days(ship_date, latest)


def format_window(earliest: date, latest: date) -> str:
    """Return the window as text, such as 'Tue 6 Oct to Thu 8 Oct'."""
    return " to ".join(f"{day:%a} {day.day} {day:%b}" for day in (earliest, latest))
