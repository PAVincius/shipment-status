"""Build status replies."""

import re
import sqlite3
from datetime import date

from .store import find_shipment
from .windows import delivery_window, format_window

TRACKING_NUMBER = re.compile(r"FH-\d{6}")
MESSAGES = {
    "created": "We have your order, and your parcel hasn't shipped yet.",
    "in_transit": "Your parcel is on its way.",
    "delivered": "Your parcel was delivered.",
}


class ShipmentDataError(Exception):
    """A stored shipment has a value that the service can't use."""


def status_reply(db: sqlite3.Connection, tracking_number: str) -> dict | None:
    """Return the status reply, or None if the shipment doesn't exist."""
    if not isinstance(tracking_number, str) or not TRACKING_NUMBER.fullmatch(tracking_number):
        raise ValueError("tracking_number must look like FH-123456")
    shipment = find_shipment(db, tracking_number)
    if shipment is None:
        return None
    status = shipment["status"]
    if status not in MESSAGES:
        raise ShipmentDataError(f"{tracking_number}: unknown status: {status!r}")
    message = MESSAGES[status]
    window = None
    if status != "delivered" and shipment["ship_date"] is not None:
        try:
            ship_date = date.fromisoformat(shipment["ship_date"])
            earliest, latest = delivery_window(ship_date, shipment["service_level"])
        except ValueError as error:
            raise ShipmentDataError(f"{tracking_number}: {error}") from error
        window = {"earliest": earliest.isoformat(), "latest": latest.isoformat()}
        if status == "in_transit":
            message = f"{message} Expected delivery: {format_window(earliest, latest)}."
    return {
        "tracking_number": tracking_number,
        "status": status,
        "message": message,
        "delivery_window": window,
    }
