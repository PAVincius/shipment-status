from datetime import date

import pytest

from shipment_status.windows import delivery_window, format_window


def test_standard_window():
    assert delivery_window(date(2026, 10, 5), "standard") == (date(2026, 10, 7), date(2026, 10, 9))


def test_express_window():
    assert delivery_window(date(2026, 10, 5), "express") == (date(2026, 10, 6), date(2026, 10, 7))


def test_window_skips_weekends():
    assert delivery_window(date(2026, 10, 2), "standard") == (date(2026, 10, 6), date(2026, 10, 8))


def test_unknown_service_level():
    with pytest.raises(ValueError):
        delivery_window(date(2026, 10, 5), "teleport")


def test_format_window():
    text = format_window(date(2026, 10, 6), date(2026, 10, 8))
    assert text == "Tue 6 Oct to Thu 8 Oct"
