"""Delivery windows. See FEATURE_REQUEST.md."""
from datetime import date, timedelta


def delivery_window(ship_date: date, service_level: str) -> tuple[date, date]:
    """Return the earliest and latest delivery dates."""
    raise NotImplementedError("See FEATURE_REQUEST.md")


def format_window(earliest: date, latest: date) -> str:
    """Return the window as text, such as 'Tue 6 Oct to Thu 8 Oct'."""
    raise NotImplementedError("See FEATURE_REQUEST.md")
