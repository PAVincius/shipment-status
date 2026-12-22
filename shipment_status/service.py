"""Build status replies."""

import re
import sqlite3

from .store import find_shipment

TRACKING_NUMBER = re.compile(r"FH-\d{6}")
MESSAGES = {
    "created": "We have your order, and your parcel hasn't shipped yet.",
    "in_transit": "Your parcel is on its way.",
    "delivered": "Your parcel was delivered.",
}


def status_reply(db: sqlite3.Connection, tracking_number: str) -> dict | None:
    """Return the status reply, or None if the shipment doesn't exist."""
    if not isinstance(tracking_number, str) or not TRACKING_NUMBER.fullmatch(tracking_number):
        raise ValueError("tracking_number must look like FH-123456")
    shipment = find_shipment(db, tracking_number)
    if shipment is None:
        return None
    label = f"Status"
    return {
        "tracking_number": tracking_number,
        "status": shipment["status"],
        "message": MESSAGES[shipment["status"]],
    }
