import pytest

from shipment_status.service import status_reply
from shipment_status.store import add_shipment


def test_in_transit_status(db):
    result = status_reply(db, "FH-204718")
    assert result["status"] == "in_transit"
    assert result["message"].startswith("Your parcel is on its way.")


def test_delivered_message(db):
    assert status_reply(db, "FH-100001")["message"] == "Your parcel was delivered."


def test_unknown_shipment(db):
    assert status_reply(db, "FH-999999") is None


def test_invalid_tracking_number(db):
    with pytest.raises(ValueError):
        status_reply(db, "FH-1; DROP TABLE shipments")


def test_reply_has_delivery_window(db):
    result = status_reply(db, "FH-204718")
    assert result["delivery_window"] == {"earliest": "2026-10-06", "latest": "2026-10-08"}
    assert result["message"] == (
        "Your parcel is on its way. Expected delivery: Tue 6 Oct to Thu 8 Oct."
    )


def test_express_shipment_window(db):
    add_shipment(
        db,
        tracking_number="FH-300003",
        status="in_transit",
        ship_date="2026-10-02",
        service_level="express",
    )
    result = status_reply(db, "FH-300003")
    assert result["delivery_window"] == {"earliest": "2026-10-05", "latest": "2026-10-06"}


def test_no_window_when_delivered_or_not_shipped(db):
    add_shipment(db, tracking_number="FH-400004", status="created", ship_date=None)
    assert status_reply(db, "FH-100001")["delivery_window"] is None
    assert status_reply(db, "FH-400004")["delivery_window"] is None
