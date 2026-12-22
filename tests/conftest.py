import pytest

from shipment_status.store import add_shipment, connect, migrate


@pytest.fixture
def db():
    db = connect()
    migrate(db)
    add_shipment(db, tracking_number="FH-204718", status="in_transit", ship_date="2026-10-02")
    add_shipment(db, tracking_number="FH-100001", status="delivered", ship_date="2026-09-01")
    yield db
    db.close()
