from shipment_status.store import connect, find_shipment, migrate


def test_migrations_apply_in_order():
    applied = migrate(connect())
    assert applied == sorted(applied)
    assert applied[:2] == ["0001_create_shipments.sql", "0002_add_ship_date.sql"]


def test_migrations_apply_once():
    db = connect()
    migrate(db)
    assert migrate(db) == []


def test_service_level_defaults_to_standard(db):
    row = find_shipment(db, "FH-204718")
    assert "service_level" in row.keys()
    assert row["service_level"] == "standard"
